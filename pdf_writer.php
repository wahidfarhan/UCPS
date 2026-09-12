<?php
/**
 * Clean & Elegant Pure PHP PDF Generator for cPanel Shared Hosting
 * Zero dependencies, Zero external binaries, 100% PHP native.
 * Features: Automatic Markdown & Slash Cleaning, Balanced A4 Margins.
 */
class PurePHP_PDF {
    private $pages = [];

    public function __construct() {}

    public function addPageText($text_content, $title = "Optimized Document") {
        $clean_text = $this->cleanMarkdown($text_content);
        $raw_lines = explode("\n", $clean_text);
        
        $all_lines = [];
        foreach ($raw_lines as $line) {
            $line_str = trim($line);
            if ($line_str === "") {
                $all_lines[] = "";
                continue;
            }
            // Wrap text at 100 characters for full page width
            $wrapped = wordwrap($line_str, 100, "\n", true);
            foreach (explode("\n", $wrapped) as $wl) {
                $all_lines[] = trim($wl);
            }
        }

        // Spacious page height fits ~38 lines comfortably with 16.5pt line height
        $lines_per_page = 38;
        $page_chunks = array_chunk($all_lines, $lines_per_page);
        
        if (empty($page_chunks)) {
            $page_chunks = [["No content available."]];
        }

        foreach ($page_chunks as $chunk) {
            $this->pages[] = [
                'title' => $title,
                'lines' => $chunk
            ];
        }
    }

    public function output($destination_path) {
        $pdf = "%PDF-1.4\n";
        $offsets = [0];
        
        $objects = [];
        // Obj 1: Catalog
        $objects[1] = "1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n";
        
        // Obj 2: Pages
        $page_count = count($this->pages);
        $kids = [];
        for ($i = 0; $i < $page_count; $i++) {
            $kids[] = (3 + $i * 2) . " 0 R";
        }
        $kids_str = implode(" ", $kids);
        $objects[2] = "2 0 obj\n<< /Type /Pages /Kids [{$kids_str}] /Count {$page_count} >>\nendobj\n";
        
        // Build individual pages & content streams
        for ($i = 0; $i < $page_count; $i++) {
            $page_obj_id = 3 + $i * 2;
            $contents_obj_id = 4 + $i * 2;
            
            $objects[$page_obj_id] = "{$page_obj_id} 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 << /Type /Font /Subtype /Type1 /BaseFont /Helvetica >> /F2 << /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >> >> >> /Contents {$contents_obj_id} 0 R >>\nendobj\n";
            
            // Header Title (Top, x=36, y=805)
            $stream = "BT\n/F2 11.5 Tf\n36 805 Td\n(" . $this->escape($this->pages[$i]['title']) . ") Tj\nET\n";
            
            // Full Width Single Column Body Text (x=36, y=770..45, line spacing=16.5)
            $stream .= "BT\n/F1 10.5 Tf\n36 770 Td\n16.5 TL\n";
            foreach ($this->pages[$i]['lines'] as $line) {
                if ($line === "") {
                    $stream .= "T*\n";
                } else {
                    $stream .= "(" . $this->escape($line) . ") '\n";
                }
            }
            $stream .= "ET\n";

            // Footer Page Counter (Bottom)
            $page_num_str = "Page " . ($i + 1) . " of " . $page_count;
            $stream .= "BT\n/F1 9 Tf\n265 22 Td\n(" . $this->escape($page_num_str) . ") Tj\nET\n";
            
            $length = strlen($stream);
            $objects[$contents_obj_id] = "{$contents_obj_id} 0 obj\n<< /Length {$length} >>\nstream\n{$stream}endstream\nendobj\n";
        }
        
        // Assemble Objects into PDF
        $body = "";
        $max_obj = 2 + $page_count * 2;
        for ($id = 1; $id <= $max_obj; $id++) {
            $offsets[$id] = strlen($pdf) + strlen($body);
            $body .= $objects[$id];
        }
        
        $xref_offset = strlen($pdf) + strlen($body);
        $xref = "xref\n0 " . ($max_obj + 1) . "\n0000000000 65535 f \n";
        for ($id = 1; $id <= $max_obj; $id++) {
            $xref .= sprintf("%010d 00000 n \n", $offsets[$id]);
        }
        
        $trailer = "trailer\n<< /Size " . ($max_obj + 1) . " /Root 1 0 R >>\nstartxref\n{$xref_offset}\n%%EOF";
        
        $full_pdf_content = $pdf . $body . $xref . $trailer;
        file_put_contents($destination_path, $full_pdf_content);
        return count($this->pages);
    }

    private function cleanMarkdown($str) {
        // Clean non-printable ASCII
        $str = preg_replace('/[^\x20-\x7E\x0A\x0D]/', ' ', $str);
        
        // Remove AI Markdown bold tags (**text** -> text) while keeping single asterisks for multiplication/pointers
        $str = str_replace('**', '', $str);
        
        // Remove Markdown line headers (e.g. "### Heading") while preserving C preprocessors like "#include"
        $str = preg_replace('/^\s*#{1,6}\s+([A-Za-z])/m', '$1', $str);
        
        // Normalize LaTeX escaped parentheses \( -> ( and \) -> )
        $str = str_replace('\(', '(', $str);
        $str = str_replace('\)', ')', $str);
        
        return $str;
    }

    private function escape($str) {
        // Escape backslashes, open parenthesis, and close parenthesis for standard PDF stream format
        $str = str_replace('\\', '\\\\', $str);
        $str = str_replace('(', '\(', $str);
        $str = str_replace(')', '\)', $str);
        return $str;
    }
}
