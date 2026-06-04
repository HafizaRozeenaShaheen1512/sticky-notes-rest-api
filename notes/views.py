#from django.shortcuts import render

# Create your views here.
from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from rest_framework import status
from .repositories import NoteRepository

class NoteViewSet(ViewSet):

    repo = NoteRepository()

    def list(self, request):
        return Response(self.repo.get_all())

    def retrieve(self, request, pk=None):
        return Response(self.repo.get_by_id(pk))

    def create(self, request):
        note = self.repo.create(request.data)
        return Response(note, status=status.HTTP_201_CREATED)

    def update(self, request, pk=None):
        note = self.repo.update(pk, request.data)
        return Response(note)

    def destroy(self, request, pk=None):
        self.repo.delete(pk)
        return Response(status=status.HTTP_204_NO_CONTENT)
