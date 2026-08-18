from django.urls import path

from .views import index, detail, phones_by_category, save_comment , uppdate_comment,delete_comment

urlpatterns = [
    path('', index, name='home'),
    path('category/<int:category_id>/', phones_by_category, name='phones_by_category'),
    path('phone/<int:phone_id>/', detail, name='detail'),
    path('add/comment/<int:phone_id>/', save_comment, name='save_comment'),
    path('update/comment/<int:comment_id>/',uppdate_comment, name='update_comment'),
    path('delete/comment/<int:comment_id>/', delete_comment, name='delete_comment'),
]
