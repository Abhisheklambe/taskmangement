from django.shortcuts import render

# Create  views here.
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Task
from rest_framework import status
from .serializers import TaskSerializer
from .permissions import IsAdminRole
from accounts.models import User
 #task  assign here
class AssignTaskView(APIView):
    permission_classes = [IsAuthenticated, IsAdminRole]

    def post(self, request):
        assigned_to_id = request.data.get("assigned_to")
        try:
            assigned_user = User.objects.get(id=assigned_to_id)
        except User.DoesNotExist:
                return Response(
                {"error": "Assigned user does not exist"},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = TaskSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(created_by=request.user,assigned_to=assigned_user)
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    


# class MyTaskView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         # if id:
#         #     try: 
#         #         task=Task.objects.get(id=id, assigned_to=request.user)
                    
 
#         #     except Task.DoesNotExist:
#         #         return Response({"error":"task is not found"},status=status.HTTP_404_NOT_FOUND)
#         #     serializer=TaskSerializer(task)
#         #     return Response(serializer.data)
#            # if id jar provide keli nasel tr show all record 
#         tasks = Task.objects.filter(assigned_to=request.user)
#         serializer = TaskSerializer(tasks, many=True)
#         return Response(serializer.data)
    
class MyTaskView(APIView):
    permission_classes = [IsAuthenticated]

    #  GET (list OR single)
    def get(self, request, id=None):

        if id:
            try:
                task = Task.objects.get(id=id)
            except Task.DoesNotExist:
                return Response(
                    {"error": "Task not found"},
                    status=status.HTTP_404_NOT_FOUND
                )

            # user ला task assign आहे का check
            if task.assigned_to != request.user:
                return Response(
                    {"error": "Not allowed"},
                    status=status.HTTP_403_FORBIDDEN
                )

            serializer = TaskSerializer(task)
            return Response(serializer.data)

        tasks = Task.objects.filter(assigned_to=request.user)
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data)

    #  PUT (only ADMIN / creator)
    def put(self, request, id):
        try:
            task = Task.objects.get(id=id)
        except Task.DoesNotExist:
            return Response(
                {"error": "Task not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        if request.user != task.created_by:
            return Response(
                {"error": "Only admin can update this task"},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = TaskSerializer(task, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    #  PATCH (partial update)
    def patch(self, request, id):
        try:
            task = Task.objects.get(id=id)
        except Task.DoesNotExist:
            return Response(
                {"error": "Task not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        if request.user != task.created_by:
            return Response(
                {"error": "Only admin can update this task"},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = TaskSerializer(task, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    # A DELETE
    def delete(self, request, id):
        try:
            task = Task.objects.get(id=id)
        except Task.DoesNotExist:
            return Response(
                {"error": "Task not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        if request.user != task.created_by:
            return Response(
                {"error": "Only admin can delete this task"},
                status=status.HTTP_403_FORBIDDEN
            )

        task.delete()
        return Response(
            {"msg": "Task deleted"},
        )