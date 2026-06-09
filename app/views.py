from django.shortcuts import render, get_object_or_404
from .models import Applicant
from .serializers import ApplicantSerializers
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def application_list(request):
    applications = Applicant.objects.all()
    serializers = ApplicantSerializers(applications, many=True)
    return Response(serializers.data)

@api_view(['POST'])
def application_create(request):
    serializer = ApplicantSerializers(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)

@api_view(["PUT"])
def application_update(request, pk):
    application = get_object_or_404(Applicant, pk=pk)
    serializer = ApplicantSerializers(application, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({
            "message": "Muvaffiqiyatli yangilandi",
            'data': serializer.data
        }, status=200)
    return Response(serializer.errors)

@api_view(['DELETE'])
def application_delete(request, pk):
    application = get_object_or_404(Applicant, pk=pk)
    application.delete()
    return Response({
        'message': "O'chirildi",
    },status=204)

@api_view(['GET'])
def application_detail(request, pk):

    application = get_object_or_404(Applicant, pk=pk)
    
    serializer = ApplicantSerializers(application)
    return Response({
        'message': 'detail view',
        'data': serializer.data
    }, status=200)