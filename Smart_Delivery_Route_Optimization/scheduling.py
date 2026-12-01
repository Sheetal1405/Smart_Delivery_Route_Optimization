class DeliveryScheduler:

    # ==================================================
    # 1. EARLIEST DEADLINE FIRST
    # ==================================================
    @staticmethod
    def earliest_deadline_first(deliveries):

        # Sort according to deadline
        scheduled = sorted(
            deliveries,
            key=lambda delivery: delivery["deadline"]
        )

        return scheduled

    # ==================================================
    # 2. SHORTEST TRAVEL TIME FIRST
    # ==================================================
    @staticmethod
    def shortest_travel_time_first(deliveries):

        # Sort according to travel time
        scheduled = sorted(
            deliveries,
            key=lambda delivery: delivery["travel_time"]
        )

        return scheduled

    # ==================================================
    # 3. VALUE / DISTANCE RATIO
    # ==================================================
    @staticmethod
    def value_distance_ratio(deliveries):

        # Calculate priority ratio
        for delivery in deliveries:

            if delivery["distance"] > 0:
                delivery["ratio"] = (
                    delivery["value"] /
                    delivery["distance"]
                )
            else:
                delivery["ratio"] = 0

        # Higher ratio gets higher priority
        scheduled = sorted(
            deliveries,
            key=lambda delivery: delivery["ratio"],
            reverse=True
        )

        return scheduled

    # ==================================================
    # DISPLAY SCHEDULE
    # ==================================================
    @staticmethod
    def display_schedule(deliveries, title):

        print("\n" + "=" * 65)
        print(title)
        print("=" * 65)

        print(
            f"{'ID':<10}"
            f"{'Customer':<18}"
            f"{'Deadline':<12}"
            f"{'Time':<10}"
            f"{'Distance':<12}"
            f"{'Value':<10}"
        )

        print("-" * 65)

        for delivery in deliveries:

            print(
                f"{delivery['id']:<10}"
                f"{delivery['customer']:<18}"
                f"{delivery['deadline']:<12}"
                f"{delivery['travel_time']:<10}"
                f"{delivery['distance']:<12}"
                f"{delivery['value']:<10}"
            )