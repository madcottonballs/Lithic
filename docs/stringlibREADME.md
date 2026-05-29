# Details
* stringlib is a library for niche-r string manipulation.

# arrays of strings functions

## loadArr(string buffer, i32 idx, ptr arr)
buffer is the text you want to write, idx is the index in the array, arr is a ptr to the string array
Ex:
>stringlib.loadArr("hello world", 0, &example);

## readArr(ptr original)
read a string from a pointer to a string 
you should enter the *already indexed* array element, so if you want to read the first element of the strarray, you should pass in arr[0]
Ex:
>stringlib.readArr(arr[0]);

## printArr(ptr arr)
Displays a formatted string array to the terminal.
Ex:
>stringlib.printArr(&arr);

# strcpy(ptr base, string buffer)
Copies the contents of the buffer to the memory location pointed to by the base.
Auto-appends a null character to the buffer.
Does not do bounds-checking, so ensure buffer is at least the size of the buffer + 1 (for null terminator).
Ex:
```
let ptr dest = malloc(10);
let string org = "hello";
stringlib.strcpy(dest, org);
```