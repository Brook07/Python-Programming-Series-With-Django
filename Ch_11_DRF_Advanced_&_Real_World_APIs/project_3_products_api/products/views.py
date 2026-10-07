from rest_framework import generics, mixins

from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Product
from .serializers import ProductSerializer


class ProductMixinView(
	mixins.ListModelMixin,
	mixins.CreateModelMixin,
	generics.GenericAPIView,
):
	# GenericAPIView supplies queryset, serializer handling, and get_object().
	# It is needed because mixins only provide actions; they do not handle HTTP
	# methods or know which model and serializer the actions should use.
	queryset = Product.objects.all()
	serializer_class = ProductSerializer

	def get(self, request, *args, **kwargs):
		# ListModelMixin.list() serializes the queryset and returns a response.
		return self.list(request, *args, **kwargs)

	def post(self, request, *args, **kwargs):
		# CreateModelMixin.create() validates request.data and saves the object.
		return self.create(request, *args, **kwargs)


class ProductDetailMixinView(
	mixins.RetrieveModelMixin,
	mixins.UpdateModelMixin,
	mixins.DestroyModelMixin,
	generics.GenericAPIView,
):
	queryset = Product.objects.all()
	serializer_class = ProductSerializer

	def get(self, request, *args, **kwargs):
		# RetrieveModelMixin.retrieve() returns one serialized object.
		return self.retrieve(request, *args, **kwargs)

	def put(self, request, *args, **kwargs):
		# UpdateModelMixin.update() validates and updates request.data.
		return self.update(request, *args, **kwargs)

	def delete(self, request, *args, **kwargs):
		# DestroyModelMixin.destroy() deletes the object and returns 204.
		return self.destroy(request, *args, **kwargs)


# Equivalent shorter implementation:
# These generic views combine GenericAPIView with the same mixin behavior.
class ProductList(generics.ListCreateAPIView):
	queryset = Product.objects.all()
	serializer_class = ProductSerializer


class ProductDetail(generics.RetrieveUpdateDestroyAPIView):
	queryset = Product.objects.all()
	serializer_class = ProductSerializer
