class MedianFinder {
public:
    MedianFinder() {
    }
    
    void addNum(int num) {
        data.push_back(num);
        sort(data.begin(), data.end());
        cout << "The data is: ";
        for (int d : data) 
            cout << d << " ";
        cout << endl;
    }
    
    double findMedian() {
        double middle = data.size()/2;
        cout << "The two middle values are: ";
        cout << data[floor(middle)-1] << " " << data[ceil(middle)] << endl;
        cout << floor(middle)-1 << " " << ceil(middle) << endl;
        return (data[floor(middle)] + data[ceil(middle)]) / 2;
    }

private:
    vector<int> data;
};
