import django_tables2 as tables
from .models import Agent

class AgentTable(tables.Table):
    class Meta:
        model = Agent
        template_name = "django_tables2/bootstrap5.html"  # Bootstrap 5 style
        fields = ("name", "role", "email", "status", "created_at")
        attrs = {
            "class": "table table-striped table-hover table-bordered align-middle",
            "thead": {"class": "table-dark"},  # Dark header row
        }
