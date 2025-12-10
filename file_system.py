import sys

class FileSystemNode:
    def __init__(self, name, is_directory=False, parent=None):
        self.name = name
        self.is_directory = is_directory
        self.parent = parent
        self.children = {}  # Dictionary mapping name to FileSystemNode

    def add_child(self, node):
        self.children[node.name] = node

class FileSystem:
    def __init__(self):
        self.root = FileSystemNode("/", is_directory=True)
        self.current_node = self.root

    def mkdir(self, name):
        if name in self.current_node.children:
            print(f"Error: '{name}' already exists.")
            return
        new_dir = FileSystemNode(name, is_directory=True, parent=self.current_node)
        self.current_node.add_child(new_dir)

    def touch(self, name):
        if name in self.current_node.children:
            print(f"Error: '{name}' already exists.")
            return
        new_file = FileSystemNode(name, is_directory=False, parent=self.current_node)
        self.current_node.add_child(new_file)

    def cd(self, path):
        if path == "/":
            self.current_node = self.root
            return
        
        if path == "..":
            if self.current_node.parent:
                self.current_node = self.current_node.parent
            return

        # Handle simple relative paths (one level) for now as per basic requirements
        # Can be expanded to handle complex paths like a/b/c
        if path in self.current_node.children:
            child = self.current_node.children[path]
            if child.is_directory:
                self.current_node = child
            else:
                print(f"Error: '{path}' is not a directory.")
        else:
            print(f"Error: Directory '{path}' not found.")

    def ls(self, recursive=False):
        self._ls_node(self.current_node, recursive, indent=0)

    def _ls_node(self, node, recursive, indent):
        # If it's the current node (top level of ls), just list children
        # Recursive logic is a bit different: usually ls -R lists current dir, then subdirs.
        
        if not node.is_directory:
             # Should not happen if called on current_node which is always dir, 
             # but good for safety
             print("  " * indent + node.name)
             return

        # List all children first
        for name, child in sorted(node.children.items()):
            prefix = "  " * indent
            suffix = "/" if child.is_directory else ""
            print(f"{prefix}{name}{suffix}")
        
        # If recursive, dive into directories
        if recursive:
            for name, child in sorted(node.children.items()):
                if child.is_directory:
                    print(f"\n{ '  ' * indent }./{name}:")
                    self._ls_node(child, recursive, indent) # Recursion doesn't need indentation increase for standard ls -R format usually, but let's keep it simple or mimic standard ls -R
                    # Standard ls -R format:
                    # .:
                    # file1 dir1
                    #
                    # ./dir1:
                    # file2
                    
                    # Refinement for ls -R style output might be better implemented separately properly, 
                    # but for a tree view (which is often what simple sims want), indentation is nice.
                    # Let's stick to a simple tree-like structure or just simple recursion.
                    # The prompt asked for "ls -R (recursive list) are great exercises in tree traversal".
                    
                    # Let's try to mimic standard `ls -R` behavior which is more instructive.
                    
    def ls_recursive(self, node, path="."):
        # Standard ls -R behavior simulation
        # First list current node contents
        print(f"{path}:")
        dirs = []
        for name, child in sorted(node.children.items()):
            suffix = "/" if child.is_directory else ""
            print(f"{name}{suffix}", end="  ")
            if child.is_directory:
                dirs.append(child)
        print("\n")

        # Then recurse
        for child in dirs:
            new_path = f"{path}/{child.name}"
            self.ls_recursive(child, new_path)

def main():
    fs = FileSystem()
    print("Simple File System Simulator")
    print("Commands: mkdir <name>, touch <name>, cd <path>, ls [-R], exit")
    
    while True:
        try:
            # Show current path prompt (simplified)
            # Reconstruct path for prompt
            path = []
            curr = fs.current_node
            while curr:
                path.append(curr.name)
                curr = curr.parent
            # path is reversed, root is at end
            prompt_path = "/".join(reversed(path)).replace("//", "/")
            if prompt_path == "": prompt_path = "/" # Should not happen with root name "/"
            
            command_input = input(f"{prompt_path} $ ").strip().split()
            if not command_input:
                continue

            cmd = command_input[0]
            args = command_input[1:]

            if cmd == "exit":
                break
            elif cmd == "mkdir":
                if args:
                    fs.mkdir(args[0])
                else:
                    print("Usage: mkdir <name>")
            elif cmd == "touch":
                if args:
                    fs.touch(args[0])
                else:
                    print("Usage: touch <name>")
            elif cmd == "cd":
                if args:
                    fs.cd(args[0])
                else: 
                     # cd without args usually goes home/root, let's go root
                     fs.cd("/")
            elif cmd == "ls":
                if "-R" in args:
                    fs.ls_recursive(fs.current_node)
                else:
                    # Simple ls
                    for name, child in sorted(fs.current_node.children.items()):
                        suffix = "/" if child.is_directory else ""
                        print(f"{name}{suffix}", end="  ")
                    print() # Newline
            else:
                print(f"Unknown command: {cmd}")

        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
