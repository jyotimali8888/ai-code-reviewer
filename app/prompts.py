
ISSUE_EXPLANATIONS = {
    "long_function": {
        "title": "Long Function",
        "problem": "This function contains too many lines of code.",
        "impact": "Long functions are harder to understand, test, debug, and maintain.",
        "suggestion": "Break the function into smaller functions, each responsible for one task.",
    },

    "missing_docstring": {
        "title": "Missing Docstring",
        "problem": "This function does not have a documentation string.",
        "impact": "Other developers may find it difficult to understand the function's purpose.",
        "suggestion": "Add a short docstring describing what the function does.",
    },

    "unused_import": {
        "title": "Unused Import",
        "problem": "An imported module or name is not used in the code.",
        "impact": "Unused imports create unnecessary dependencies and reduce code cleanliness.",
        "suggestion": "Remove the import if it is not required.",
    },

    "high_complexity": {
        "title": "High Cyclomatic Complexity",
        "problem": "This function contains too many decision paths.",
        "impact": "Complex functions are harder to test, understand, and maintain.",
        "suggestion": "Simplify conditional logic and divide the function into smaller functions.",
    },

    "security_issue": {
        "title": "Potential Security Issue",
        "problem": "The code uses a potentially dangerous function such as eval() or exec().",
        "impact": "Executing untrusted input can allow arbitrary code execution.",
        "suggestion": "Avoid eval() and exec(). Use safer alternatives appropriate to the task.",
    },

    "duplicate_function": {
        "title": "Duplicate Function",
        "problem": "Two functions have identical code structures.",
        "impact": "Duplicated code increases maintenance effort and can cause inconsistent updates.",
        "suggestion": "Consider extracting shared logic into one reusable function.",
    },
}

def explain_issue(issue_type, issue_name, details=None):
    """
    Return a structured explanation for a detected code issue.
    """

    explanation = ISSUE_EXPLANATIONS.get(issue_type)

    if explanation is None:
        return None

    return {
        "type": issue_type,
        "title": explanation["title"],
        "name": issue_name,
        "problem": explanation["problem"],
        "impact": explanation["impact"],
        "suggestion": explanation["suggestion"],
        "details": details or {},
    }
