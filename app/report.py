import json
#---------------------------------
# Generate code review report
# --------------------------------

def generate_report(result):
    report = []

    report.append("=" * 40)
    report.append("       AI CODE REVIEW REPORT")
    report.append("=" * 40)

    report.append("")
    report.append(f"Project: {result['project_name']}")
    report.append(f"Python Files: {result['python']}")

    report.append("")
    report.append("Quality Scores")
    report.append("-" * 40)

    for analysis in result["python_analysis"]:
        score = analysis.get("quality_score", "N/A")

        report.append(
            f"{analysis['file']} : {score}/100"
        )

    return "\n".join(report)
    # --------------------------------
# Generate JSON report
# --------------------------------

def generate_json_report(result):
    json_data = {
        "project": result["project_name"],
        "python_files": result["python"],
        "files": []
    }

    for analysis in result["python_analysis"]:
        file_data = {
            "file": analysis["file"],
            "quality_score": analysis.get("quality_score", "N/A"),
            "functions": analysis["functions"],
            "classes": analysis["classes"],
            "imports": analysis["imports"],
            "long_functions": analysis["long_functions"],
            "complex_functions": analysis["complex_functions"],
            "missing_docstrings": analysis["missing_docstrings"],
            "unused_imports": analysis["unused_imports"],
            "security_issues": analysis["security_issues"],
            "duplicates": analysis["duplicates"]
        }

        json_data["files"].append(file_data)

    return json.dumps(json_data, indent=4)