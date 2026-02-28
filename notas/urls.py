from django.urls import path
from notas.views import index, dashboard, cadastroNotas,deleteNotas, updateNotas, update

urlpatterns = [
    path('', index,name='index'),
    path('dashboard/', dashboard, name='dash'),
    path('projeto/', dashboard, name='project'),
    path('contato/', dashboard, name='contact'),
    path('notas/CadastroNotas',cadastroNotas, name='cadastroNotas'),
    path('notas/deleteNotas/<int:id>/',deleteNotas, name='deleteNotas'),
    path('notas/update/<int:id>/', update, name="update"),
    path('notas/updateNotas/<int:id>/', updateNotas, name='updateNotas'),

]
