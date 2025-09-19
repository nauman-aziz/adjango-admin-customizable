from django.contrib import admin
from django_tables2 import RequestConfig
from .models import Agent
from .tables import AgentTable   # 👈 import your table class

@admin.register(Agent)
class AgentAdmin(admin.ModelAdmin):
    change_list_template = "admin/agents/agent/change_list.html"

    def changelist_view(self, request, extra_context=None):
        table = AgentTable(Agent.objects.all())
        RequestConfig(request).configure(table)
        extra_context = extra_context or {}
        extra_context["custom_table"] = table
        return super().changelist_view(request, extra_context=extra_context)
