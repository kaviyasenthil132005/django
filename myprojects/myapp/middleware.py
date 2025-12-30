from django.http import HttpResponse

#from time import time

class Mymiddleware:
    def __init__(self,get_response):
        self .get_response = get_response
        print("middleware initialized....")

    def __call__(self, Request):
        print("before view(request intercepted)")
       
        response = self.get_response(Request)
     

        print("after view(response going to browwser..)")
        return response