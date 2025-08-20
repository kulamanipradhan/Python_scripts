import re

txt = "The rain in Spain"
x = re.search("^The.*Spain$", txt)
if x:
    print("yes we have match")
else:
    print("No, we do not have a match")