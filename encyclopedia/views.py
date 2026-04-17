from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse
from random import choice
import markdown2
from . import util





def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })



def entry(request, name):
    md = util.get_entry(name) #Get Markdown content for entry
    if md is None:
        return render(request, "encyclopedia/error.html", {
            "name": name.lower()
        })
    
    #Convert Markdown to HTML
    html = markdown2.markdown(md)

    return render(request, "encyclopedia/entry.html", {
        "name": name,
        "html": html
    })



def search(request):
    #Get query from URL
    q = request.GET.get("q")

    if q:
        entries = util.list_entries()

        #Converts entries and query to lowercase and checks if query is present in the entry
        matches = [entry for entry in entries if q.lower() in entry.lower()]

        #If it is an exact match, load that page
        if len(matches) == 1 and matches[0].lower() == q.lower():
            return redirect("entry", name=matches[0])
        else:
            #Else, show list of matches
            return render(request, "encyclopedia/search.html", {
                "entries": matches,
                "q": q
            })
    else:
        return HttpResponse(status=204)



def newpage(request):
    if request.method == "POST":
        entries = util.list_entries()
        form = request.POST

        title = form["title"]
        content = form["content"]

        #Check if title already exists
        if title.lower() in [entry.lower() for entry in entries]:
                check = "title found"
                return render(request, "encyclopedia/newpage.html", {
                    "check": check
                })
        else: 
            #Save new entry
            util.save_entry(title, content)
            check = "entry accepted"

            return render(request, "encyclopedia/newpage.html", {
                "check": check,
                "title": title
            })
    else:
        return render(request, "encyclopedia/newpage.html")
    



def editpage(request, name):
    if request.method == "POST":
        form = request.POST
        title = form["title"]
        content = form["content"]

        #Overwrite existing entry with new content
        util.save_entry(title, content)
        return redirect("entry", name=name)
    else:
        #Load existing entry
        content = util.get_entry(name)
        
        if content is None:
            return render(request, "encyclopedia/error.html", {
                "name": name.lower()
            })
        
        
        return render(request, "encyclopedia/editpage.html", {
            "title": name,
            "content": content
        })
    

def random(request):
    entries = util.list_entries()
    random_entry = choice(entries)
    return HttpResponseRedirect(reverse("entry", kwargs={"name": random_entry}))