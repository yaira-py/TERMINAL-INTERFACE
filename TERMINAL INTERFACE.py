import sys

print("-"*40)
print("NEXUS REMOTE SERVER TERMINAL INTERFACE")
print("sysyem interlized. type ur command below")
print("-"*40)

while True:
  command=input("\nnexus_core@root:~$ ").strip().lower()
  if command =="help":
    print("available core command\n")
    print("status- check system health metrics")
    print("rebot- perform a soft system reset")
    print("clear- print spacing line to clear the screen")
    print("shutdown- terminate terminal connection and exit")

  elif command =="status":
    print("\n current system metrics ")
    print("CPU USAGE: 14.2% | RAM USAGE: 4.1% / 8.0 gb ")
    print("Network: connected | firewall: active")

  elif command =="reboot":
    print("initiate soft system reboot sequence")
    print("flushing chat cache...[ok]")
    print("re-indexing file nodes..[ok]")
    print("system core reboot complete successfully")

  elif command =="clear":
    print("-"*40)
    print("terminal view clear")

  elif command =="shutdown":
    print("\n serving secure connection link..")
    print("saving terminal state log...done")
    print("goodbye operator")
    break

  else:
    print(f"unknown command: {command}. type help for opitions ")
