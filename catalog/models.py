from django.db import models

from core.models import BaseModel


class Category(BaseModel):
    slug = models.SlugField(
        'URL-метка',
        max_length=100,
        unique=True
    )

    class Meta(BaseModel.Meta):
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'


class Ingredient(BaseModel):
    class Meta(BaseModel.Meta):
        verbose_name = 'Ингредиент'
        verbose_name_plural = 'Игредиенты'


class Product(BaseModel):
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='products',
        verbose_name='Категория'
    )
    slug = models.SlugField(
        'URL-метка',
        max_length=150,
        unique=True
    )
    aroma = models.CharField(
        'Аромат',
        max_length=100,
        blank=True
    )
    weight_grams =  models.PositiveIntegerField(
        'Вес (г)',
        default=100
    )
    price = models.DecimalField(
        'Цена (р)',
        max_digits=8,
        decimal_places=2
    )
    ingredients = models.ManyToManyField(
        Ingredient,
        related_name='products',
        blank=True,
        verbose_name='Состав'
    )
    image_url = models.URLField(
        'Ссылка на фото',
        blank=True
    )
    is_available = models.BooleanField(
        'В наличии',
        default=True
    )
    created_at = models.DateTimeField(
        'Дата добавления',
        auto_now_add=True
    )

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['-created_at']
    
    def __str__(self):
        return f'{self.name} ({self.weight_grams} г)'
