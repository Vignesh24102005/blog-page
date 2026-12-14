from django.shortcuts import render,redirect
from django.http import HttpResponse,Http404
from django.urls import reverse
from .models import Post,Contact,AboutUs
from .forms import ContactForm
# demo data
# posts=[
#     {'id':1,'title':'first post','content':'this is the first post content'},
#     {'id':2,'title':'second post','content':'this is the second post content'},
#     {'id':3,'title':'third post','content':'this is the third post content'},
#     {'id':4,'title':'fourth post','content':'this is the fourth post content'},
#     {'id':5,'title':'fifth post','content':'this is the fifth post content'},
# ]

# Create your views here.
def index(request):
    blog_title='Latest Posts'
    posts=Post.objects.all()  # ORM
    # return HttpResponse("Hello World")
    return render(request,"blog/index.html",{'posts':posts,'blog_title':blog_title})

def detail(request,post_id):
    # return HttpResponse(f"viewing post detail page and the id is {post_id}")
    # demo data
    # post=next((item for item in posts if item['id']==int(post_id)),None)
    # getting data from model by post_id
    try:
        post=Post.objects.get(pk=post_id)
    except Post.DoesNotExist:
        raise Http404("Post does not exist")
    return render(request,'blog/detail.html',{'post':post})

def old_url_redirect(request):
    return redirect(reverse('blog:new_page_url'))

def new_url_view(request):
    return HttpResponse("this is a new_url page")

def contact(request):
    if request.method=='POST':
        form=ContactForm(request.POST)
        if form.is_valid():
            # manually save to DB
            Contact.objects.create(
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                message=form.cleaned_data['message']
            )
            success_message='Your message has been saved in the database!'
            return render(request,'blog/contact.html',{
                'form':ContactForm(), # reset form
                'success_message':success_message
            })
    else:
        form=ContactForm()
    return render(request,'blog/contact.html',{'form':form})

def about(request):
    about_content=AboutUs.objects.first()
    if about_content is None or not about_content:
        about_content="Default content goes here"
        # replace with your desired default
    else:
        about_content=about_content.content
    return render(request,'blog/about.html',{'about_content':about_content})






# http://127.0.0.1:8000/blog/ -show hello world,index.html file now
# http://127.0.0.1:8000/blog/post/1-viewing post detail page and the id is 1 port/2 id is 2 now show detail.html file link is same
# http://127.0.0.1:8000/blog/post/detail/ id is detail
# http://127.0.0.1:8000/blog/new_url/-this is a new_url page
# http://127.0.0.1:8000/blog/old_url/- enter it actually goes to new _url page because we redirect it  http://127.0.0.1:8000/blog/new_url/-this is a new_url page

# redirect- move to another website
# reverse-move to another page in current website 

# http://127.0.0.1:8000/blog/contacl/ -for contact page fill the form the form data stored in sql table blog-> table-> blog contact-> table then run it store the form data inside it
