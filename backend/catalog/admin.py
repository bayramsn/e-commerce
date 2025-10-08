from django.contrib import admin

from .models import Category, Product, ProductImage, ProductReview, ProductVariant


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 0


class ProductVariantInline(admin.TabularInline):
    model = ProductVariant
    extra = 0


class ProductReviewInline(admin.TabularInline):
    model = ProductReview
    extra = 0


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'featured', 'stock', 'rating')
    list_filter = ('category', 'featured')
    search_fields = ('name', 'description', 'tags')
    prepopulated_fields = {'slug': ('name',)}
    inlines = [ProductImageInline, ProductVariantInline, ProductReviewInline]


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ('label',)


admin.site.register(ProductImage)
admin.site.register(ProductVariant)
admin.site.register(ProductReview)
