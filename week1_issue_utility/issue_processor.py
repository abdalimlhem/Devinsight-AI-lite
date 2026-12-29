def add_issue(self, issue_id: int, title: str, priority: str, status: str = "open"):
        if any(item["id"] == issue_id for item in self.issues):
            raise IssueValidationError(f"معرّف القضية مكرر: {issue_id}")
        if not title or len(title.strip()) < 3:
            raise IssueValidationError("عنوان القضية يجب أن يكون 3 أحرف على الأقل.")
        prio = priority.lower()
        if prio not in self.VALID_PRIORITIES:
            raise IssueValidationError(f"الأولوية غير صالحة: {priority}")

        issue = {
            "id": issue_id,
            "title": title.strip(),
            "priority": prio,
            "status": status.lower(),
        }
        self.issues.append(issue)
        return issue

    def sort_by_priority(self):
        """ترتيب القضايا حسب الأهمية O(n log n)."""
        order = {"high": 1, "medium": 2, "low": 3}
        return sorted(self.issues, key=lambda item: order.get(item["priority"], 99))