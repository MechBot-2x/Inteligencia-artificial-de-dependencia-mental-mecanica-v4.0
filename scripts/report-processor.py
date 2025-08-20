#!/usr/bin/env python3
# CI Report Processor v4.0

import json
import sys
from typing import Dict, List


def process_report(report_path: str) -> Dict:
    """Process analysis report for CI integration"""
    with open(report_path) as f:
        data = json.load(f)

    return {
        "summary": generate_summary(data),
        "annotations": generate_annotations(data),
    }


def generate_summary(data: Dict) -> str:
    """Generate markdown summary"""
    return f"""
    ## Dependency Analysis Results
    
    | Metric | Count |
    |--------|-------|
    | Critical Issues | {data['stats']['critical']} |
    | Warnings | {data['stats']['warnings']} |
    | Dependencies Checked | {data['stats']['dependencies']} |
    """


def generate_annotations(data: Dict) -> List[Dict]:
    """Generate CI annotations for GitHub/GitLab"""
    return [
        {
            "path": issue["file"],
            "start_line": issue["line"],
            "end_line": issue["line"],
            "annotation_level": (
                "warning" if issue["severity"] == "warning" else "failure"
            ),
            "message": f"{issue['description']}\nSolution: {issue['solution']}",
        }
        for issue in data["issues"]
    ]


if __name__ == "__main__":
    report = process_report(sys.argv[1])
    print(json.dumps(report, indent=2))
