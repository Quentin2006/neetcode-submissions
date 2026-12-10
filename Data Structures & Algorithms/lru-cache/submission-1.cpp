class LRUCache {
public:
    LRUCache(int capacity) {
        LRUcache = capacity;
    }
    
    int get(int key) {
        if (data[key])
            return data[key];
        return -1;
    }
    
    void put(int key, int value) {
        if (small.size() >= LRUcache) {
            // remove smallest, 
            int small_key = small.top().second;
            small.pop();

            data.erase(small_key);
        }

        if (!data[key]) {
            // update val in small 
            pair<int, int> add;
            add.first = value;
            add.second = key;
            small.push(add);
        }

        data[key] = value;
    }

private:
    int LRUcache;
    // priority queue, maps value: key
    priority_queue<pair<int, int>, vector<pair<int,int>>, greater< pair<int,int> > > small;
    // maps key to val
    unordered_map<int, int> data;

};
