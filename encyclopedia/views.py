from django.shortcuts import render, redirect
import markdown2
from django.urls import reverse
from . import util
import random

def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request, title):
    content = util.get_entry(title)
    if content is None:
        return render(request, "encyclopedia/error.html",{
            "title": title
        })
    html = markdown2.markdown(content)

    return render(request, "encyclopedia/entry.html", {
        "title": title,
        "content": html
    })

def search(request):
    query = request.GET.get("q")
    entries = util.list_entries()

    # Exact Match! 
    if query in entries:
        return redirect("entry", title=query)
    
    # Partial Match! 
    results = []
    for entry in entries :
        if query.lower() in entry.lower():
            results.append(entry)
        
    return render(request, "encyclopedia/search.html", {
        "results": results,
        "query": query
    })

def new(request):
    if request.method == "POST":
        title = request.POST.get("title").strip()
        content = request.POST.get("content")

        # Basic Validation!
        if not title :
            return render(request, "encyclopedia/new.html", {
                "error": "Title cannot be empty!"
            })
        
        # Check duplicate!
        entries = util.list_entries()
        if title.lower() in [e.lower() for e in entries]:
            return render(request, "encyclopedia/new.html", {
                "error": "An entry with this title already exists!",
                "title": title,
                "content":content,
            })
        util.save_entry(title, content)
        return redirect("entry", title=title)
    
    # Get Request
    return render(request, "encyclopedia/new.html")


def edit(request, title):
    if request.method == "POST":
        content = request.POST.get("content")

        util.save_entry(title, content)

        return redirect("entry", title=title )
    # GET request ! 
    content = util.get_entry(title)
    return render(request, "encyclopedia/edit.html", {
        "title": title,
        "content": content
    })


def random_page(request):
    entries = util.list_entries()
    title = random.choice(entries)
    return redirect("entry", title=title )

