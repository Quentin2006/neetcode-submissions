class Solution {
public:
    int evalRPN(vector<string>& tokens) {

        // Input: tokens = ["1","2","+","3","*","4","-"]
        // total = 1, temp = null
        // total = 1, temp = 2
        // total = 3, temp = null
        // total = 3, temp = 3
        // total = 9, temp = null
        // total = 9, temp = 4
        // total = 5, temp = null

        if (tokens.empty()) return 0;

        // itililize total to first int
        int total = stoi(tokens[0]);

        string temp;

        // iterate through every token
        for (int i = 1; i < tokens.size(); ++i) {
            // if '+' || '-' || '*' || '/'
            // do calulation and clear temp
            if (tokens[i] == "+") {
                total += stoi(temp);
                temp.clear();
            }

            else if (tokens[i] == "-") {
                total -= stoi(temp);
                temp.clear();
            }

            else if (tokens[i] == "*") {
                total *= stoi(temp);
                temp.clear();
            }

            else if (tokens[i] == "/") { 
                total /= stoi(temp);
                temp.clear();
            }

            // hold onto int
            else 
                temp += tokens[i];
        }

        return total;




    }
};
