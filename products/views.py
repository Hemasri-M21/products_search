from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Product
from .serializers import ProductSerializer
from django.shortcuts import get_object_or_404

class ProductListAPIView(APIView):

    def get(self, request):

        products = Product.objects.all()

        serializer = ProductSerializer(
            products,
            many=True
        )

        return Response(serializer.data)

class ProductDetailAPIView(APIView):

    def get(self, request, pk):

        product = get_object_or_404(
            Product,
            pk=pk
        )

        serializer = ProductSerializer(product)

        return Response(serializer.data)
class ProductByCategoryAPIView(APIView):

    def get(self, request, category):

        products = Product.objects.filter(
            category__iexact=category
        )

        serializer = ProductSerializer(
            products,
            many=True
        )

        return Response(serializer.data)
class ProductSearchAPIView(APIView):

    def get(self, request):

        query = request.GET.get("q", "").lower()
        if not query:
            return Response(
                {
                    "error": "Search query is required."
                    },
                    status=400
                    )

        products = Product.objects.all()

        ranked_products = []

        for product in products:

            score = 0

            if query in product.category.lower():
                score = 100

            elif query in product.tags.lower():
                score = 80

            elif query in product.product_name.lower():
                score = 60

            elif query in product.product_description.lower():
                score = 40

            if score > 0:
                ranked_products.append(
                    (score, product)
                )

        ranked_products.sort(
            key=lambda x: x[0],
            reverse=True
        )

        final_products = [
            item[1]
            for item in ranked_products
        ]

        serializer = ProductSerializer(
            final_products,
            many=True
        )

        return Response(serializer.data)