class Solution {
public:
    int carFleet(int target, vector<int>& position, vector<int>& speed) {

        // will hold all the pos of each car at time t
        int * delta_pos = new int [position.size()];
        // initlizes delta pos
        for (int i = 0; i < position.size(); ++i) 
            delta_pos[i] = position[i];

        int fleets = 0;
        bool finished = false;
        // go untill vector is empty
        while (!finished) {
            // add speed[i] to delta_pos[i] to update loc
            for (int i = 0; i < position.size(); ++i) {
                if (delta_pos[i] != -1)
                    delta_pos[i] += speed[i];
            }

            // go though array to check if we hit target,
            for (int i = 0; i < position.size(); ++i)  {
                if (delta_pos[i] >= target && delta_pos[i] != -1) {
                    ++fleets;
                    break;
                }
            }
            
            int num_left = 0;
            // check if there are any remaning cars yet to finish
            for (int i = 0; i < position.size(); ++i)  {
                if (delta_pos[i] < target && delta_pos[i] != -1) ++num_left;
                else delta_pos[i] = -1;
            }

            if (num_left == 0) 
                finished = true;
        }
        
        return fleets;

    }
};
