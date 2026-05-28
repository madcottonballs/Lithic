import json
import os
class State:
    def __init__(self):
        self.namespace: list[dict[str, any]] = [{}]
        self.os = os
        self.types = {}
        self.traceback = []
        self.user_functions: dict[str, dict[str, object]] = {}
        self.raw_source = ""
        self.line = 1
        self.current_source = ""
        self.LITHIC_ROOT = os.path.dirname(os.path.abspath(__file__))
        self.STDLIB_PATH = "stdlib" # os.path.join(self.LITHIC_ROOT, "stdlib")   #  os.path.join will be used in final version, but for now we can just use a relative path since the working directory is always the project root 
        self.aliases: list[str] = list()
        self.structs: dict[str, dict[str, str]] = {} # maps struct names to dicts mapping field names to types
        with open("src\\config.json", "r") as file:
            config = json.load(file)
            
            self.function_names = config["function_names"]
            self.control_flow = config["control_flow"]
            self.primitives = config["primitives"]

        self.types = {
            "string": t.string,
            "i32": t.i32,
            "boolean": t.boolean,
            "array": t.array,
            "char": t.char,
            "i64": t.i64,
            "i8": t.i8,
            "i16": t.i16,
            "u32": t.u32,
            "u64": t.u64,
            "u8": t.u8,
            "u16": t.u16,
            "ptr": t.ptr,
            "tuple": t.ltctuple,
            "file": t.file,
        }

        self.reserved_keywords = set(
            [
                # literals
                "true",
                "false",
                # operators-as-keywords
                "not",
            ]
        )
        self.reserved_keywords.update(self.types.keys())
        self.reserved_keywords.update(self.control_flow)
        self.reserved_keywords.update(self.function_names)
    def error(self, message, print_tokens=False, tokens=[]):
        """Centralized error handling for the LTC interpreter. This module defines custom exception classes and error handling functions to provide consistent and informative error messages throughout the interpreter. Not done yet*"""
        print("Lithic Traceback (most recent call last):")
        for i, v in enumerate(self.traceback):
            print(f"In {v}( ... )")
        print(f"Line: '{self.current_stmt}'")
        #print(f"Lithic Error: {message}")
        if print_tokens:
            print("-----TOKENS:-------")
            for v in tokens:
                print(f"\t{type(v).__name__}:\t{v.val}")
        raise RuntimeError(message) # * temporary during development; will implement more sophisticated error handling later
        #exit(1)

def main(raw_source: str):
    ltc = State()
    ltc.raw_source = raw_source + "\nmain();"
    ltc.namespace = [{}] # global scope is the first dict in the list; new dicts are pushed for new scopes. Each dict maps variable names to {"type": type_name, "addr": mem_address} entries.
    ltc.user_functions = {} # maps function names to {"arg_types": [...], "arg_names": [...], "body": "..."}


import sys

if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SyntaxError("Invalid command syntax, see README.md for help")
    
    filename = sys.argv[1]

    if not os.path.isfile(filename):
        raise FileNotFoundError(f"File '{filename}' could not be opened because it does not exist")

    with open(sys.argv[1], "r") as f:
        raw_source = f.read()

    if len(sys.argv) == 3: # custom bytearray initalize size
        bytearray_size = sys.argv[2]
        
        try:
            bytearray_size = int(bytearray_size)
        except:
            raise TypeError(f"'{bytearray_size}' is not a valid custom memory size")
        
        if bytearray_size <= 0:
            raise ValueError("Memory size must be a positive integer")
        
        print("===OUTPUT===")
        main(raw_source, bytearray_size)
    else:
        print("===OUTPUT===")
        main(raw_source)
