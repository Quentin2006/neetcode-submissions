class Solution {
public:
    int evalRPN(vector<string>& tokens) {
        stack <string> s;

        for (int i = tokens.size() -1; i >= 0; --i) 
            s.push(tokens[i]);
        
        
        // inits val with top val
        int calc = stoi(s.top());
        s.pop();

        while (!s.empty()) {
            int cur = stoi(s.top());

            s.pop();
            if (s.top() == "+") 
                calc += cur;

            if (s.top() == "-") 
                calc -= cur;

            if (s.top() == "*") 
                calc *= cur;

            if (s.top() == "/") 
                calc /= cur;
           
            s.pop();
        }
        
        return calc;
        
    }
};
