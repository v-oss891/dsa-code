def insertnew(head, val , pos):
    newnode=Node(val)
    if pos==1:
        newnode.next=head
        if head:
            head.prev=newnode
        return newnode
    temp=head
    for _ in range(pos-2):
        temp=temp.next
    newnode.next=temp.next 
    newnode.prev=temp 
    if temp.next:
        temp.next.prev=newnode
    temp.next=newnode
    return head
