/*
// Definition for a Node.
class Node {
public:
    int val;
    Node* next;
    Node* random;
    
    Node(int _val) {
        val = _val;
        next = NULL;
        random = NULL;
    }
};
*/

class Solution {
public:
    Node* copyRandomList(Node* head) {
        // copy list into new head, ignoreing ramdom ptrs;
        Node * new_head = new Node(-1);

        Node * temp_cur = head;
        Node * new_cur = new_head;
        while (temp_cur) {
            new_cur -> val = temp_cur -> val;

            if (!(temp_cur -> next))
                new_cur -> next = nullptr;

            else new_cur -> next = new Node(-1);
            
            new_cur = new_cur -> next;
        }

        while (new_head) 
            cout << new_head -> val << "";
        


        // copy over random ptrs
            // if cur -> random
                // see what cur -> random -> val is
                // go though list till we find matching val
                // set new_head's cur random ptr to mathcing val

            // else set ptr to nullptr

        return Node(-1);
        
    }
};
