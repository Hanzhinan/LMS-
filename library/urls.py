from django.urls import path, re_path
from library import views
from django.contrib.auth import views as auth_views

app_name = 'library'

urlpatterns = [
    re_path(r'^$', views.index, name='index'),
    re_path(r'^books/$', views.books, name='books'),
    re_path(r'^books/(?P<book_isbn>[^/]+)/$', views.book, name='book'),
    re_path(r'^books/(?P<book_isbn>[^/]+)/addcomment/$', views.addcomment, name='addcomment'),

    re_path(
        r'^signin/$',
        auth_views.LoginView.as_view(template_name='signin.html'),
        name='signin'
    ),

    re_path(r'^signup/$', views.signup, name='signup'),
    re_path(r'^signout/$', views.signout, name='signout'),
    re_path(r'^profile/$', views.profile, name='profile'),
    re_path(r'^profile/profile_edit/$', views.profile_edit, name='profile_edit'),

    re_path(
        r'^profile/password_edit/$',
        auth_views.PasswordChangeView.as_view(
            template_name='password_edit.html',
            success_url='/signout/'
        ),
        name='password_edit'
    ),

    re_path(r'^loans/$', views.loans, name='loans'),
    re_path(r'^comments/$', views.comments, name='comments'),
    re_path(r'^deletecomment/(?P<comment_comno>\d+)/$', views.deletecomment, name='deletecomment'),
    re_path(r'^loan/(?P<storage_stono>\d+)/$', views.loan, name='loan'),
    re_path(r'^return/(?P<loan_loanno>\d+)/$', views.return_book, name='return_book'),
    re_path(r'^addbook/$', views.addbook, name='addbook'),
    re_path(r'^deletebook/(?P<storage_stono>\d+)/$', views.deletebook, name='deletebook'),
    re_path(r'^loans/renew/(?P<loan_loanno>\d+)/$', views.renew, name='renew'),
    re_path(r'^reserves/$', views.reserves, name='reserves'),
    re_path(r'^reserves/(?P<storage_stono>\d+)/$', views.reservebook, name='reservebook'),
    re_path(r'^reserves/(?P<reserve_reno>\d+)/confirm/$', views.confirmreserve, name='confirmreserve'),
]
