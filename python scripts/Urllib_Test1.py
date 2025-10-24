import urllib.request
import urllib.parse
import re
x = urllib.request.urlopen("https://en.wikipedia.org/wiki/Miscegenation")
X = x.read()
Decode1 = re.findall(r"<p>(.*?)</p>",str(X))
Decode2 = str(Decode1)
New_File = open("Wiki_Data.txt","w")
New_File.write(Decode2)
New_File.close()

Word1 = Decode2.count("The")
Word2 = Decode2.count("Be")
Word3 = Decode2.count("To")
Word4 = Decode2.count("Of")
Word5 = Decode2.count("And")

print(Decode2.count("the")+ Word1,"The")
print(Decode2.count("be")+ Word2,"Be")
print(Decode2.count("to")+ Word3,"To")
print(Decode2.count("of")+ Word4,"Of")
print(Decode2.count("and")+ Word5,"And")
