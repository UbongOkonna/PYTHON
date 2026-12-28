from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Shoe
from .serializers import ShoeSerializer
from django.shortcuts import get_object_or_404


@api_view(["GET", "POST"])
def shoe_list(request):
    if request.method == "GET":
        shoes = Shoe.objects.all()
        serializer = ShoeSerializer(shoes, many=True)
        return Response(serializer.data)

    if request.method == "POST":
        serializer = ShoeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET","PUT", "PATCH", "DELETE"])
def shoe_detail(request, pk):
    shoe = get_object_or_404(Shoe, pk=pk)

    if request.method == "GET":
        serializer = ShoeSerializer(shoe)
        return Response(serializer.data)

    elif request.method in ["PUT", "PATCH"]:
        partial = request.method == "PATCH"
        serializer = ShoeSerializer(shoe, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        shoe.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

