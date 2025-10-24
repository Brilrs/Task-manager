
from django.http import HttpResponse
from .models import Project,Task
from django.shortcuts import render
# Create your views here.
def index(request):
    title='Django course!!!'
    return render(request, 'index.html',{
        'title':title
    })
    #return HttpResponse("Index page")

def lista_tareas(request):
    tareas=[
        {'titulo':'Aprende Django',"completada":True},
        {'titulo':'Crear gestor de tareas','completada':False},
        {'titulo':'Desplegar app', 'completada':False}
    ]
    return render(request,'tareas.html',{'tareas':tareas})

def about(request):
    usename=120
    return render(request,'about.html',{
        'usename':usename
    })
    #return HttpResponse('About')

def hello(request,username):
    return HttpResponse("<h2>Hello %s</h2>"%username)


def project(request):
    #projects=list(Project.objects.values())
    project=Project.objects.all()
    return render(request, 'projects.html',{
        'projects':project
    })
    #return JsonResponse(projects,safe=False)

def tasks(request):
    #task=Task.objects.get(title=title)
    tasks=Task.objects.all()
    return render(request, 'task.html',{
        'tasks':tasks
    })
   # task=get_object_or_404(Task,id=id)
   # return HttpResponse('tasks: %s' % task.title)