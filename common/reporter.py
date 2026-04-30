import os
import json
from datetime import datetime

class ReportGenerator:
    REPORT_DIR = "reports"

    @staticmethod
    def init():
        os.makedirs(ReportGenerator.REPORT_DIR, exist_ok=True)

    @staticmethod
    def create_report(module_name, result_list):
        ReportGenerator.init()
        total = len(result_list)
        pass_cnt = sum(1 for item in result_list if item["是否通过"])
        fail_cnt = total - pass_cnt

        report = {
            "测试模块": module_name,
            "执行时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "总用例数": total,
            "通过数": pass_cnt,
            "失败数": fail_cnt,
            "测试结论": "PASS" if fail_cnt == 0 else "FAIL",
            "用例详情": result_list
        }

        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        json_path = os.path.join(ReportGenerator.REPORT_DIR, f"{module_name}_report_{ts}.json")
        md_path = os.path.join(ReportGenerator.REPORT_DIR, f"{module_name}_report_{ts}.md")

        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(report, f, ensure_ascii=False, indent=2)

        md = f"""# {module_name} 测试报告
执行时间：{report['执行时间']}
总用例：{total} | 通过：{pass_cnt} | 失败：{fail_cnt}
结论：{report['测试结论']}

| 场景 | 结果 | 是否通过 |
|------|------|----------|
"""
        for item in result_list:
            icon = "✅" if item["是否通过"] else "❌"
            md += f"| {item['场景']} | {item['结果']} | {icon} |\n"

        with open(md_path, "w", encoding="utf-8") as f:
            f.write(md)

        report["报告_JSON"] = json_path
        report["报告_MD"] = md_path
        return report