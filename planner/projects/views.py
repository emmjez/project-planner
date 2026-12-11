from django.shortcuts import render

from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView

from .models import Project,Task

from .serializer import ProjectSerializer

from .models import AssignedProject

from .serializer import AssignedProjectSerializer,TaskSerializer

from .models import Task

from rest_framework.views import APIView

from rest_framework.response import Response

from planner.utils import generate_tasks 

# Create your views here.

class ProjectListCreateView(ListCreateAPIView):

    queryset = Project.objects.filter(active_status=True)

    serializer_class = ProjectSerializer

class ProjectRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):

    lookup_field = 'uuid'

    queryset = Project.objects.filter(active_status=True)
    
    serializer_class = ProjectSerializer

    def perform_destroy(self, instance):
        instance.active_status = False

        instance.save()

class AssignedProjectListCreateView(ListCreateAPIView):

    queryset = AssignedProject.objects.filter(active_status=True).select_related('project','coordinator').prefetch_related('developers')

    serializer_class = AssignedProjectSerializer


class AssignedProjectRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):

    lookup_field = 'uuid'

    queryset = AssignedProject.objects.filter(active_status=True).select_related('project','coordinator').prefetch_related('developers')

    serializer_class = AssignedProjectSerializer
    
    
    def perform_destroy(self, instance):
        instance.active_status = False

        instance.save()


class TaskListCreateView(ListCreateAPIView):

    def get_queryset(self):

        uuid = self.request.query_params.get('project')


        if uuid :

            assigned_project = AssignedProject.objects.get(uuid=uuid)

        # tasks = assigned_project.task_set.all()   reverse look up without related name
            tasks = assigned_project.assigned_tasks.filter(active_status=True).select_related('assigned_project','assigned_to')    # reverse look up with related name

            return tasks

        return Task.objects.filter(active_status=True)

        

    serializer_class = TaskSerializer


class TaskRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):

    lookup_field = 'uuid'

    queryset = Task.objects.filter(active_status=True).select_related('assigned_project','assigned_to')

    serializer_class = TaskSerializer
    
    
    def perform_destroy(self, instance):
        instance.active_status = False

        instance.save()

class TaskCreateWithAi(APIView):

    def post(self,request,*args,**kwargs):

        uuid = kwargs.get('uuid')

        assigned_project = AssignedProject.objects.get(uuid=uuid)

        result = generate_tasks(assigned_project)

        print(result.tasks)



        return Response(status=200)










