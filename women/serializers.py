from rest_framework import serializers

from women.models import Women, Category


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']


class WomenSerializer(serializers.ModelSerializer):
    cat_name = serializers.CharField(source='cat.name', read_only=True)


    time_create = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S', read_only=True)
    time_update = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S', read_only=True)

    class Meta:
        model = Women
        fields = ['id', 'title', 'content', 'time_create', 'time_update', 'is_published', 'cat', 'cat_name']