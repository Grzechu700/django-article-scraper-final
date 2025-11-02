from rest_framework import viewsets
from .models import Article
from .serializers import ArticleSerializer


class ArticleViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ArticleSerializer

    def get_queryset(self):
        queryset = Article.objects.all().order_by("-created_at")
        source = self.request.query_params.get("source")

        if source:
            queryset = queryset.filter(source_url__contains=source)

        return queryset
