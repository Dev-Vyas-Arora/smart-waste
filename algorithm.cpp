#include <iostream>
#include <fstream>
#include <vector>
#include <cmath>
#include <limits>
#include <algorithm>
#include <sstream> 

struct House {
    int id;
    std::string name;
    double lat;
    double lon;
};

double toRadians(double degree) {
    return degree * M_PI / 180.0;
}

double calculateDistance(double lat1, double lon1, double lat2, double lon2) {
    const double R = 6371; 
    lat1 = toRadians(lat1);
    lon1 = toRadians(lon1);
    lat2 = toRadians(lat2);
    lon2 = toRadians(lon2);

    double dlat = lat2 - lat1;
    double dlon = lon2 - lon1;

    double a = sin(dlat/2) * sin(dlat/2) +
               cos(lat1) * cos(lat2) *
               sin(dlon/2) * sin(dlon/2);
    double c = 2 * atan2(sqrt(a), sqrt(1-a));
    return R * c;
}

int main() {
    std::ifstream file("houses.csv");
    std::string line;
    std::vector<House> readyHouses;

    getline(file, line);
    while (getline(file, line)) {
        House h;
        char comma;
        std::string readyStr;
        std::stringstream ss(line);
        ss >> h.id >> comma;
        getline(ss, h.name, ',');
        ss >> h.lat >> comma >> h.lon >> comma >> readyStr;
        if (readyStr == "True") {
            readyHouses.push_back(h);
        }
        if (h.id == 0)
            readyHouses.insert(readyHouses.begin(), h);
    }

    int n = readyHouses.size();
    std::vector<std::vector<double>> dist(n, std::vector<double>(n));

    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            dist[i][j] = calculateDistance(readyHouses[i].lat, readyHouses[i].lon,
                                           readyHouses[j].lat, readyHouses[j].lon);

    std::vector<int> perm;
    for (int i = 1; i < n; i++) perm.push_back(i);

    double minDist = std::numeric_limits<double>::max();
    std::vector<int> bestPath;

    do {
        double total = dist[0][perm[0]];
        for (int i = 0; i < perm.size() - 1; i++)
            total += dist[perm[i]][perm[i+1]];
        total += dist[perm.back()][0];

        if (total < minDist) {
            minDist = total;
            bestPath = perm;
        }
    } while (std::next_permutation(perm.begin(), perm.end()));

    std::ofstream out("output.txt");
    out << readyHouses[0].name << " -> ";
    for (int idx : bestPath)
        out << readyHouses[idx].name << " -> ";
    out << readyHouses[0].name << "\n";
    out << "Total Distance: " << minDist << " km\n";
    out.close();

    return 0;
}
