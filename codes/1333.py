# Given the array restaurants where  restaurants[i] = [idi, ratingi, veganFriendlyi, pricei, distancei].
# You have to filter the restaurants using three filters.
# The veganFriendly filter will be either true (meaning you should only include restaurants with veganFriendlyi set to true) or false (meaning you can include any restaurant).
# In addition, you have the filters maxPrice and maxDistance which are the maximum value for price and distance of restaurants you should consider respectively.
# Return the array of restaurant IDs after filtering, ordered by rating from highest to lowest.
# For restaurants with the same rating, order them by id from highest to lowest.
# For simplicity veganFriendlyi and veganFriendly take value 1 when it is true, and 0 when it is false.

# https://leetcode.com/problems/filter-restaurants-by-vegan-friendly-price-and-distance/

# Beats 100% in runtime and memory!
class Solution(object):
    def filterRestaurants(self, restaurants, veganFriendly, maxPrice, maxDistance):
        return [i[0] for i in sorted((j for j in restaurants if (not veganFriendly or j[2]) and (j[3] <= maxPrice) and (j[4] <= maxDistance)), key=lambda x:(x[1],x[0]), reverse=True)]
