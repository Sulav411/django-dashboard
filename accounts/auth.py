# if request comes from admin then go to admin page 
# else go to user page

from django.shortcuts import redirect

def admin_only(func):

    def wrapper(request, *args, **kwargs):
        if request.user.is_staff:
            return func(request,*args,**kwargs)
        else:
            return redirect("homepage")
    return wrapper