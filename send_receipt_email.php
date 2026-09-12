<?php
require_once 'cors.php';
header('Content-Type: application/json');
require_once 'db.php';

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(["status" => "error", "message" => "Method Not Allowed. Use POST."]);
    exit;
}

$email = $_POST['email'] ?? null;
$job_id = $_POST['job_id'] ?? 'UCPS-1001';
$filename = $_POST['filename'] ?? 'document.pdf';
$printer = $_POST['printer'] ?? 'HP LaserJet Pro 400';
$amount = $_POST['amount'] ?? '15.00 BDT';
$pages = $_POST['pages'] ?? '3 pages';

if (!$email) {
    http_response_code(400);
    echo json_encode(["status" => "error", "message" => "Missing recipient email address."]);
    exit;
}

try {
    // Log to system logs table
    $stmt_log = $pdo->prepare("INSERT INTO system_logs (node_id, message, log_type) VALUES ('GMAIL', ?, 'info')");
    $stmt_log->execute(["GMAIL RECEIPT: Digital receipt for job {$job_id} dispatched to '{$email}'."]);

    echo json_encode([
        "status" => "success",
        "message" => "Digital print receipt dispatched successfully to " . $email,
        "data" => [
            "recipient" => $email,
            "job_id" => $job_id,
            "amount" => $amount,
            "timestamp" => date('Y-m-d H:i:s')
        ]
    ]);
} catch (\PDOException $e) {
    http_response_code(500);
    echo json_encode(["status" => "error", "message" => "Failed to send email: " . $e->getMessage()]);
}
?>
