<?php
require_once 'cors.php';
header('Content-Type: application/json');
require_once 'db.php';

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(["status" => "error", "message" => "Method Not Allowed. Use POST."]);
    exit;
}

$google_id = $_POST['sub'] ?? $_POST['google_id'] ?? null;
$email = $_POST['email'] ?? null;
$name = $_POST['name'] ?? $_POST['full_name'] ?? 'Google Student';
$picture = $_POST['picture'] ?? $_POST['avatar'] ?? null;
$access_token = $_POST['access_token'] ?? null;

if (session_status() === PHP_SESSION_NONE) {
    session_start();
}
if ($access_token) {
    $_SESSION['google_access_token'] = $access_token;
}

// Parse Google JWT Credential Token if passed directly from Google Identity Services
if (isset($_POST['credential'])) {
    $jwt = $_POST['credential'];
    $parts = explode('.', $jwt);
    if (count($parts) === 3) {
        $payload_json = base64_decode(str_tr($parts[1], '-_', '+/'));
        $payload = json_decode($payload_json, true);
        if ($payload) {
            $google_id = $payload['sub'] ?? $google_id;
            $email = $payload['email'] ?? $email;
            $name = $payload['name'] ?? $name;
            $picture = $payload['picture'] ?? $picture;
        }
    }
}

function str_tr($str, $from, $to) {
    return strtr($str, $from, $to);
}

if (!$email) {
    http_response_code(400);
    echo json_encode(["status" => "error", "message" => "Missing required parameter (email)"]);
    exit;
}

try {
    // Check if user exists by email or google_id
    $stmt = $pdo->prepare("SELECT * FROM users WHERE email = ? OR google_id = ?");
    $stmt->execute([$email, $google_id]);
    $user = $stmt->fetch();

    if ($user) {
        // Update user avatar and google_id if missing
        $stmt_upd = $pdo->prepare("UPDATE users SET full_name = ?, avatar = ?, google_id = ? WHERE user_id = ?");
        $stmt_upd->execute([$name, $picture ?: $user['avatar'], $google_id ?: $user['google_id'], $user['user_id']]);
        
        $user_id = $user['user_id'];
        $role = $user['role'] ?: 'student';
    } else {
        // Create new Google student profile
        $username = strtolower(explode('@', $email)[0]);
        $pass_hash = password_hash('google_oauth_no_password', PASSWORD_BCRYPT);
        
        $stmt_ins = $pdo->prepare("INSERT INTO users (username, email, password_hash, role, full_name, avatar, google_id) VALUES (?, ?, ?, 'student', ?, ?, ?)");
        $stmt_ins->execute([$username, $email, $pass_hash, $name, $picture, $google_id]);
        $user_id = $pdo->lastInsertId();
        $role = 'student';
    }

    // Fetch refreshed user record
    $stmt_fetch = $pdo->prepare("SELECT user_id, username, email, role, full_name, avatar, student_id, dept FROM users WHERE user_id = ?");
    $stmt_fetch->execute([$user_id]);
    $res_user = $stmt_fetch->fetch();

    // Log login to system logs
    $stmt_log = $pdo->prepare("INSERT INTO system_logs (node_id, message, log_type) VALUES ('AUTH', ?, 'success')");
    $stmt_log->execute(["GOOGLE AUTH: User '{$email}' logged in successfully via Google One-Tap OAuth."]);

    echo json_encode([
        "status" => "success",
        "message" => "Logged in with Google successfully.",
        "user" => [
            "id" => intval($res_user['user_id']),
            "username" => $res_user['username'],
            "name" => $res_user['full_name'] ?: $res_user['username'],
            "email" => $res_user['email'],
            "role" => $res_user['role'],
            "avatar" => $res_user['avatar'],
            "student_id" => $res_user['student_id'] ?: '2026-G-OAUTH',
            "dept" => $res_user['dept'] ?: 'CSE'
        ]
    ]);

} catch (\PDOException $e) {
    http_response_code(500);
    echo json_encode(["status" => "error", "message" => "Google Authentication Error: " . $e->getMessage()]);
}
?>
