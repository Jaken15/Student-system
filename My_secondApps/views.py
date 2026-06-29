from django.shortcuts import render,get_object_or_404,redirect
from .models import Customer,Orders
from django.http import HttpResponse

# Create your views here.

def Registration(request):
    if request.method == "POST":
        try:
            customer = Customer.objects.create(name=request.POST.get("name"),
                                               address=request.POST.get("address"))
            
            order = Orders.objects.create(customer_name=customer,
                                          item=request.POST.get("item"),
                                          quantity=request.POST.get("quantity"))
        except Exception as e:
            return HttpResponse(e)
        else:
            order.save()
            customer.save()
            return redirect("view_order",customer_id=order.id)
        
    return render(request,"RegistrationForm.html")

def Update(request,customer_id):
    customer_order = get_object_or_404(Orders,pk=customer_id)

    if request.method == "POST":
        try:
            customer_order.item = request.POST.get('item')
            customer_order.quantity = request.POST.get("quantity")
        except Exception as e:
            return HttpResponse("Pls fill up the blank")
        else:
            customer_order.save()
            return HttpResponse(f"Name: {customer_order.customer_name}\n Item: {customer_order.item}")

    return render(request,"update.html",
                  {
                      "customer":customer_order
                  })

def delete(request):
    customers = Customer.objects.all()

    if request.method == "POST":
        customer_id = request.POST.get("customer_id")
        try:
            customer = get_object_or_404(Customer,pk=customer_id)
            customer.delete()
        except Exception as e:
            return HttpResponse(e)
        else:
            return HttpResponse("Successfully deleted",customer.name)
    return render(request,"delete.html",
                  {
                      "customers":customers
                  })
    
def ViewOrder(request,customer_id):
    customer = get_object_or_404(Customer,pk=customer_id)
    customer_order = get_object_or_404(Orders,pk=customer_id)
    return render(request,"ViewOrder.html",
                  {
                      "customer":customer,
                      "order":customer_order
                  })

