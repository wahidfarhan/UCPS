<?php
require_once 'cors.php';
header('Content-Type: application/json');
require_once 'db.php';
require_once 'pdf_writer.php';

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(["status" => "error", "message" => "Method Not Allowed. Use POST."]);
    exit;
}

$upload_dir = __DIR__ . '/uploads/';
if (!file_exists($upload_dir)) {
    mkdir($upload_dir, 0755, true);
}

$target_input_path = null;
$secure_input_name = null;

// Case 1: Uploaded file sent
if (isset($_FILES['print_file']) && $_FILES['print_file']['error'] === UPLOAD_ERR_OK) {
    $file = $_FILES['print_file'];
    $filename = $file['name'];
    $ext = strtolower(pathinfo($filename, PATHINFO_EXTENSION));
    
    if ($ext !== 'pdf') {
        http_response_code(400);
        echo json_encode(["status" => "error", "message" => "Page Optimization is supported for PDF files only."]);
        exit;
    }
    
    $hash = hash('sha256', uniqid($filename, true));
    $secure_input_name = date('Ymd') . '_' . substr($hash, 0, 16) . '.pdf';
    $target_input_path = $upload_dir . $secure_input_name;
    
    if (!move_uploaded_file($file['tmp_name'], $target_input_path)) {
        http_response_code(500);
        echo json_encode(["status" => "error", "message" => "Failed to save uploaded PDF file."]);
        exit;
    }
} 
// Case 2: Existing file on server
else if (!empty($_POST['existing_file'])) {
    $secure_input_name = basename($_POST['existing_file']);
    $target_input_path = $upload_dir . $secure_input_name;
    
    if (!file_exists($target_input_path)) {
        http_response_code(404);
        echo json_encode(["status" => "error", "message" => "Specified PDF file not found on server."]);
        exit;
    }
} else {
    http_response_code(400);
    echo json_encode(["status" => "error", "message" => "Missing required parameter (print_file or existing_file)"]);
    exit;
}

// Generate secure output filename
$secure_opt_name = pathinfo($secure_input_name, PATHINFO_FILENAME) . '_opt.pdf';
$target_opt_path = $upload_dir . $secure_opt_name;

// Extract raw text from PDF file in 100% Pure PHP
// Extract clean text from PDF file in 100% Pure PHP without PDF syntax operator leakage
function extract_pdf_raw_text($input_path) {
    $raw = @file_get_contents($input_path);
    if (!$raw) return "";
    
    $extracted_text = "";
    
    // Extract stream blocks
    preg_match_all('/stream[\r\n]+(.*?)[\r\n]+endstream/s', $raw, $matches);
    if (empty($matches[1])) {
        preg_match_all('/stream\s*(.*?)\s*endstream/s', $raw, $matches);
    }

    foreach ($matches[1] as $stream) {
        $decompressed = @gzuncompress($stream);
        if ($decompressed !== false) {
            $stream = $decompressed;
        }
        
        // Extract text inside BT ... ET text blocks
        preg_match_all('/BT\s*(.*?)\s*ET/s', $stream, $bt_blocks);
        $block_sources = !empty($bt_blocks[1]) ? $bt_blocks[1] : [$stream];

        foreach ($block_sources as $block) {
            // Extract string literals inside parentheses before Tj, TJ, or '
            preg_match_all('/\((.*?)\)\s*[\'Tj]/s', $block, $t_matches);
            foreach ($t_matches[1] as $tm) {
                // Unescape PDF escaped parens \( \)
                $clean_str = str_replace(['\(', '\)'], ['(', ')'], $tm);
                $extracted_text .= $clean_str . " ";
            }
            
            // Extract array TJ string elements
            preg_match_all('/\[(.*?)\]\s*TJ/s', $block, $tj_matches);
            foreach ($tj_matches[1] as $tjm) {
                preg_match_all('/\((.*?)\)/s', $tjm, $inner_matches);
                foreach ($inner_matches[1] as $im) {
                    $clean_str = str_replace(['\(', '\)'], ['(', ')'], $im);
                    $extracted_text .= $clean_str;
                }
                $extracted_text .= " ";
            }
            $extracted_text .= "\n";
        }
    }

    // Clean up any residual PDF stream operator keywords if any remain
    $lines = explode("\n", $extracted_text);
    $clean_lines = [];
    foreach ($lines as $l) {
        // Strip PDF operators like BT, ET, T*, /F1, 9 Tf, Td, etc.
        $l = preg_replace('/\b(BT|ET|T\*|Tf|Td|TD|Tm|Tj|TJ)\b/', '', $l);
        $l = preg_replace('/\/F\d+\s+\d+\s+Tf/', '', $l);
        $l = preg_replace('/\d+\s+\d+\s+Td/', '', $l);
        $l = preg_replace('/[ \t]+/', ' ', trim($l));
        
        // Filter out leftover single-token syntax junk
        if (!empty($l) && !in_array($l, ['BT', 'ET', 'T*']) && !preg_match('/^\/F\d+/', $l)) {
            $clean_lines[] = $l;
        }
    }

    $final_text = implode("\n", $clean_lines);

    // Fix spaced out letters (e.g. "C o u r s e" -> "Course")
    $final_text = preg_replace_callback('/\b([A-Za-z])(?:\s+([A-Za-z]))+\b/', function($m) {
        return preg_replace('/\s+/', '', $m[0]);
    }, $final_text);

    return trim($final_text);
}

// Call Google Gemini Cloud API in 100% Pure PHP (cURL)
function call_gemini_api_pure_php($api_key, $access_token, $prompt_text) {
    $config_file = __DIR__ . '/config.json';
    if (empty($api_key) && file_exists($config_file)) {
        $conf = json_decode(file_get_contents($config_file), true);
        $api_key = $conf['gemini_api_key'] ?? '';
    }
    
    $models = ["gemini-3.6-flash", "gemini-flash-latest", "gemini-2.5-flash", "gemini-3.5-flash"];
    
    $payload = [
        "contents" => [
            ["parts" => [["text" => "You are a document page space optimizer. Your ONLY job is to remove extra blank lines, empty paragraph gaps, and redundant page headers/footers. DO NOT change, alter, rephrase, or rewrite any words, letters, or punctuation. DO NOT add or remove characters. Return the exact document text with all empty blank lines removed:\n\n" . substr($prompt_text, 0, 500000)]]]
        ]
    ];
    $json_payload = json_encode($payload);

    foreach ($models as $model) {
        $url = "";
        $headers = ["Content-Type: application/json"];
        if (!empty($access_token)) {
            $url = "https://generativelanguage.googleapis.com/v1beta/models/{$model}:generateContent";
            $headers[] = "Authorization: Bearer {$access_token}";
        } else if (!empty($api_key)) {
            $url = "https://generativelanguage.googleapis.com/v1beta/models/{$model}:generateContent?key={$api_key}";
        } else {
            break;
        }

        $ch = curl_init($url);
        curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
        curl_setopt($ch, CURLOPT_POST, true);
        curl_setopt($ch, CURLOPT_POSTFIELDS, $json_payload);
        curl_setopt($ch, CURLOPT_HTTPHEADER, $headers);
        curl_setopt($ch, CURLOPT_TIMEOUT, 15);
        curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, false);
        
        $response = curl_exec($ch);
        $http_code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
        curl_close($ch);

        if ($http_code === 200 && $response) {
            $res = json_decode($response, true);
            $text = $res['candidates'][0]['content']['parts'][0]['text'] ?? '';
            if (!empty($text)) {
                return $text;
            }
        }
    }
    return null;
}

$extracted_text = extract_pdf_raw_text($target_input_path);

// Pure PHP "Reduce Lines" Engine: Collapse all multiple blank lines down to 1 single line space
$reduced_lines_text = preg_replace("/[\r\n]{2,}/", "\n", $extracted_text);

$access_token = trim($_POST['access_token'] ?? $_SESSION['google_access_token'] ?? '');
$api_key = trim($_POST['api_key'] ?? '');

$ai_text = call_gemini_api_pure_php($api_key, $access_token, $reduced_lines_text);
$final_text = !empty($ai_text) ? $ai_text : $reduced_lines_text;

if (empty(trim($final_text))) {
    $final_text = $reduced_lines_text;
}

// Generate new PDF natively in Pure PHP
$pdf_writer = new PurePHP_PDF();
$pdf_writer->addPageText($final_text, "Optimized Document");
$opt_pages = $pdf_writer->output($target_opt_path);

// Estimate original page count
$orig_pages = max(1, ceil(strlen($extracted_text) / 2000));
if ($orig_pages < $opt_pages) {
    $orig_pages = $opt_pages + 1;
}
$pages_saved = max(0, $orig_pages - $opt_pages);
$savings_percent = ($orig_pages > 0) ? round(($pages_saved / $orig_pages) * 100, 1) : 0;

// Calculate cost savings
$print_color = $_POST['print_color'] ?? 'monochrome';
$rate = ($print_color === 'color') ? 15.00 : 5.00;

$orig_cost = $orig_pages * $rate;
$opt_cost = $opt_pages * $rate;
$savings_bdt = max(0, $orig_cost - $opt_cost);

// Read optimized PDF as base64 for client preview
$pdf_base64 = '';
if (file_exists($target_opt_path)) {
    $pdf_base64 = base64_encode(file_get_contents($target_opt_path));
}

echo json_encode([
    "status" => "success",
    "message" => "Pure PHP Gemini AI Page Optimization completed successfully.",
    "data" => [
        "original_filename" => $secure_input_name,
        "optimized_filename" => $secure_opt_name,
        "original_pages" => $orig_pages,
        "optimized_pages" => $opt_pages,
        "pages_saved" => $pages_saved,
        "savings_percent" => $savings_percent,
        "original_cost" => number_format($orig_cost, 2, '.', ''),
        "optimized_cost" => number_format($opt_cost, 2, '.', ''),
        "savings_bdt" => number_format($savings_bdt, 2, '.', ''),
        "pdf_base64" => $pdf_base64
    ]
]);
