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

        // pos will be -1 when finsihed

        while (!finished) {
            // add speed[i] to delta_pos[i] to update loc
            for (int i = 0; i < position.size(); ++i) { 
                if (delta_pos[i] != -1)
                    delta_pos[i] += speed[i];
            }
            
            // will check if we already added a fleet for this iteration
            bool did_fleets = false;
            // go though array to check if we hit target,
            for (int i = 0; i < position.size(); ++i)  {
                if (delta_pos[i] >= target) {
                    delta_pos[i] = -1;
                    if (!did_fleets) {
                        ++fleets;
                        did_fleets = true;
                    }
                }
            }
            
            int num_left = 0;
            // check if there are any remaning cars yet to finish
            for (int i = 0; i < position.size(); ++i)  {
                if (delta_pos[i] < target && delta_pos[i] != -1) 
                    ++num_left;
            }

            if (num_left == 0) 
                finished = true;
        }
        
        return fleets;

    }
};
