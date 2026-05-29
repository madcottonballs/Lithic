# Details
* vectlib is a library for vector manipulation.

* vectlib.ltc is a stdlib for heterogenous resizable vectors

# implementation
vectors are implemented using the vec struct, which has the fields
* u32 size
* u32 allocated
* ptr _data
* ptr _types
size defaults to 0 and allocated defaults to 1
constants:
* 0 - i8
* 1 - i16
* 2 - i32
* 3 - i64
* 4 - u8
* 5 - u16
* 6 - u32
* 7 - u64
* 8 - boolean
* 9 - char

# functions:
## append(vec vector, ptr obj, i32 type)
appends the object to the end of the vector
if size has reached or exceeded allocated, contents of the vector are copied to a new location and allocated is doubled
type is a number between 0-9 that refers to the type of the new element, for info look at constants
returns 0 for no errors
## get(vec vector, i32 idx, string type)
returns the object located at an index in the vector
the type (ex: "i32") lets the function know what type the element in the vector is
you must keep track of the types of the elements yourself
exit(1) if idx is greater than or equal to size, otherwise return the object
supported types currently are i64, i32, i16, i8, u8, u16, u32, u64, boolean, and char
## set(vec vector, i32 idx, ptr new_obj, i32 type)
sets an element to be a new obj
new_obj paramter must be a reference to the obj, not the obj itself
type is a number between 0-9 that refers to the type of the new element, for info look at constants
if idx is greater than or equal to size, element is not changed and return(1) otherwise return(0)
## shrink(vec vector)
copies the contents of the vector to a new location, then reduces allocated to size
vec.allocated = vec.size
## delete(vec vector, i32 idx)
removes the element at the specified index
does so by shifting left all elements until the final element is a null ptr
returns the deleted ptr, or 0 if idx is not valid