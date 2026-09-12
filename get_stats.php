<?php
require_once 'cors.php';
header('Content-Type: application/json');
require_once 'db.php';

$node_id = trim($_GET['node_id'] ?? '');
$client_date = trim($_GET['date'] ?? '');

if (!$node_id) {
    echo json_encode(["status" => "success", "total_jobs" => 0, "total_revenue" => 0.00, "message" => "Missing node_id"]);
    exit;
}

try {
    // Fetch completed stats for today
    $sql = "SELECT COUNT(j.job_id) AS total_jobs, COALESCE(SUM(j.price_bdt), 0) AS total_revenue
            FROM print_jobs j
            JOIN printers p ON j.printer_id = p.printer_id
            WHERE j.status = 'Completed'
              AND (p.location LIKE ? OR p.printer_id LIKE ?)";

    $params = ["%" . $node_id . "%", "%" . $node_id . "%"];

    if ($client_date && preg_match('/^\d{4}-\d{2}-\d{2}$/', $client_date)) {
        $sql .= " AND (date(j.upload_time) = ? OR date(j.upload_time, '+6 hours') = ?)";
        $params[] = $client_date;
        $params[] = $client_date;
    }

    $stmt = $pdo->prepare($sql);
    $stmt->execute($params);
    $row = $stmt->fetch(PDO::FETCH_ASSOC);

    $total_jobs    = intval($row['total_jobs']    ?? 0);
    $total_revenue = floatval($row['total_revenue'] ?? 0.0);

    echo json_encode([
        "status"        => "success",
        "total_jobs"    => $total_jobs,
        "total_revenue" => round($total_revenue, 2),
        "debug_date"    => $client_date ? $client_date : date('Y-m-d')
    ]);

} catch (Exception $e) {
    echo json_encode([
        "status"        => "success",
        "total_jobs"    => 0,
        "total_revenue" => 0.00,
        "message"       => $e->getMessage()
    ]);
}
?>

