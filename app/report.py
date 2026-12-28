
import json


# --------------------------------
# Generate readable code review report
# --------------------------------

def generate_report(result):
    report = []

    report.append("=" * 50)
    report.append("           AI CODE REVIEW REPORT")
    report.append("=" * 50)

    report.append("")
    report.append(f"Project: {result['project_name']}")
    report.append(f"Python Files: {result['python']}")

    report.append("")
    report.append("QUALITY SCORES")
    report.append("-" * 50)

    for analysis in result["python_analysis"]:
        score = analysis.get("quality_score", "N/A")

        report.append(
            f"{analysis['file']} : {score}/100"
        )

    report.append("")
    report.append("=" * 50)
    report.append("           DETAILED ISSUE ANALYSIS")
    report.append("=" * 50)

    for analysis in result["python_analysis"]:

        report.append("")
        report.append(f"File: {analysis['file']}")

        if "error" in analysis:
            report.append("Analysis Error:")
            report.append(
                str(analysis["error"])
            )
            continue

        issues = analysis.get("issues", [])

        if not issues:
            report.append("No issues detected.")
            continue

        report.append(f"Issues Found: {len(issues)}")
        report.append("-" * 50)

        for index, issue in enumerate(issues, start=1):

            report.append("")
            report.append(
                f"{index}. {issue['title']}"
            )

            report.append(
                f"Name: {issue['name']}"
            )

            report.append(
                f"Problem: {issue['problem']}"
            )

            report.append(
                f"Impact: {issue['impact']}"
            )

            report.append(
                f"Suggestion: {issue['suggestion']}"
            )

            details = issue.get("details", {})

            if details:
                report.append(
                    f"Additional Details: {details}"
                )

    report.append("")
    report.append("=" * 50)
    report.append("             REVIEW COMPLETE")
    report.append("=" * 50)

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
            "functions": analysis.get("functions", []),
            "classes": analysis.get("classes", []),
            "imports": analysis.get("imports", []),
            "long_functions": analysis.get("long_functions", []),
            "complex_functions": analysis.get("complex_functions", []),
            "missing_docstrings": analysis.get("missing_docstrings", []),
            "unused_imports": analysis.get("unused_imports", []),
            "security_issues": analysis.get("security_issues", []),
            "duplicates": analysis.get("duplicates", []),
            "issues": analysis.get("issues", []),
            "error": analysis.get("error")
        }

        json_data["files"].append(file_data)

    return json.dumps(json_data, indent=4)
