def toh(x, src, trgt, aux):
    if x == 1:
        print(f"Move disk 1 from {src} to {trgt}")
        return
    toh(x - 1, src, aux, trgt)
    print(f"Move disk {x} from {src} to {trgt}")
    toh(x - 1, aux, trgt, src)

x = int(input("Enter the number of disks: "))
toh(x, 'A', 'C', 'B')