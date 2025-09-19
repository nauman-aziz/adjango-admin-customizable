

from django.http import HttpResponse
from django.shortcuts import render
from django_tables2 import SingleTableView
from .models import Agent
from .tables import AgentTable

def home(request):
    return HttpResponse("Welcome to the QSim project homepage!")
class AgentListView(SingleTableView):
    model = Agent
    table_class = AgentTable
    template_name = "agents/agent_list.html"

