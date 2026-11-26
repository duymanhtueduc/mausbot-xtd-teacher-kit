# -*- coding: utf-8 -*-
"""
Trình xuất Bộ Câu hỏi Trắc nghiệm sạch cho Google Forms.
Hỗ trợ 2 định dạng chuẩn:
1. Định dạng CSV tiêu chuẩn (để import trực tiếp qua Form Publisher hoặc Google Sheet).
2. Định dạng Aiken / Clean Text (để paste hàng loạt vào các script Google Forms).
Không tích hợp các nền tảng trả phí của bên thứ ba (Kahoot/Quizizz).
"""
import csv
from pathlib import Path

class GoogleFormsExporter:
    def __init__(self):
        pass

    def export_csv(self, questions, output_csv_path):
        """
        Xuất file CSV chuẩn:
        Question, Type, Option A, Option B, Option C, Option D, Correct Answer, Points, Explanation
        """
        output_csv_path = Path(output_csv_path)
        output_csv_path.parent.mkdir(parents=True, exist_ok=True)

        with open(output_csv_path, "w", encoding="utf-8-sig", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Question", "Type", "Option A", "Option B", "Option C", "Option D", "Correct Answer", "Points", "Explanation"])

            for q in questions:
                opts = q.get("options", ["", "", "", ""])
                # Đảm bảo có đủ 4 lựa chọn
                while len(opts) < 4:
                    opts.append("")
                writer.writerow([
                    q.get("question", ""),
                    q.get("type", "MULTIPLE_CHOICE"),
                    opts[0],
                    opts[1],
                    opts[2],
                    opts[3],
                    q.get("correct_answer", "A"),
                    q.get("points", 1),
                    q.get("explanation", "")
                ])
        return output_csv_path

    def export_aiken_text(self, questions, output_txt_path):
        """
        Xuất file Aiken Text chuẩn:
        Câu hỏi?
        A. Lựa chọn 1
        B. Lựa chọn 2
        C. Lựa chọn 3
        D. Lựa chọn 4
        ANSWER: A
        """
        output_txt_path = Path(output_txt_path)
        output_txt_path.parent.mkdir(parents=True, exist_ok=True)

        lines = []
        for q in questions:
            lines.append(q.get("question", ""))
            opts = q.get("options", [])
            for opt in opts:
                lines.append(opt)
            lines.append(f"ANSWER: {q.get('correct_answer', 'A')}")
            lines.append("")  # Dòng trống giữa các câu

        with open(output_txt_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

        return output_txt_path
