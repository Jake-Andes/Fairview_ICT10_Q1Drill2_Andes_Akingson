from pyscript import document

def generate_message(event):
    name = document.getElementById("name").value
    age = document.getElementById("age").value
    school = document.getElementById("school").value

    profile = f"""Student Profile:
\tName: {name}
\tAge: {age}
\tSchool: {school}
"""

    
    output_div = document.getElementById("output")
    output_div.innerText = ""

    output_div.innerText = profile

document.getElementById("generate-btn").addEventListener("click", generate_message)































































































































5861323545
676767676766767667676676766676766696147825396
