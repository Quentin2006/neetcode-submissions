/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */

class Solution {
public:
    ListNode* reverseList(ListNode* head) {
        ListNode * res = nullptr;

        reverseList(head, res);
        return res;
    }
    void reverseList(ListNode* head, ListNode * & add_to) {
        if (!head) return;
        ListNode * hold = res;
        res = new ListNode;
        res -> val = add_to -> val;
        res -> next = hold;

        return reverseList(head -> next, add_to);
    }
};
