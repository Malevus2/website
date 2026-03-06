from django.urls import path
from notas.views import index, dashboard, cadastroNotas,deleteNotas, updateNotas

urlpatterns = [
    path('', index,name='index'),
    path('dashboard/', dashboard, name='dashboard'),
    path('projeto/', dashboard, name='project'),
    path('contato/', dashboard, name='contact'),
    path('notas/CadastroNotas',cadastroNotas, name='cadastroNotas'),
    path('notas/deleteNotas/<int:id>/',deleteNotas, name='deleteNotas'),
    path('notas/updateNotas/<int:id>/', updateNotas, name='updateNotas'),

]
