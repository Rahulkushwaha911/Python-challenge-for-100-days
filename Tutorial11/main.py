"""In python, anythings that you enclose between single or double quatation mark is considered as string. A string is essentially a s sequence or array of textual data.Strings are used when working with Unicode characters."""
#Examples of the string 
name="Rahul"
print(f"Hello {name}")
#Note: It does not matter whether you enclose your strings in single or double quotes,the output remains the same.
#This is the concept of the multiline strings
poem="""The winds of the morning are quiet and kind,
Whispers of sunlight in rhythm and rhyme.
They carry the scent of a world just begun,
Softly unfolding beneath the new sun.

Dreams still linger in dew on the leaves,
While hope dances gently in fluttering sleeves.
The sky paints a promise in blue and in gold,
A canvas of courage for hearts to hold.

So rise with the breeze, let your spirit take flight,
Chase down your purpose with all of your might.
For each day is a poem, unwritten, brand new—
And the pen that will write it belongs to you."""
print(poem)
#Acessing the Character of strings
name1="Harikrishnapradhan"
#Be sure that the starting index must start with 0 of string
print(name1[0])
print(name1[1] +"\n")
for i in name1:
    print(i)