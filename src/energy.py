# Lakewood Emergency Operations Center
# Department of Energy

DISTRICT_COUNT = 2
PERIOD_COUNT = 3

MIN_OUTAGE_DURATION = 0
MAX_OUTAGE_DURATION = 24

MIN_AFFECTED_HOUSEHOLDS = 1
MIN_RESTORED_HOUSEHOLDS = 0


total_outage_duration = 0
total_restored_households = 0
total_affected_households = 0


# TODO: Process outage data for both districts.
for d in range(1, DISTRICT_COUNT + 1):
    if (d == 1):
        print("*** District 1 (Clover Park) ***")
    else:
        print("*** District 2 (Steilacoom) ***")
        
# TODO: For each district, process all time periods.
    for p in range(1, PERIOD_COUNT+1):
        outage_duration = -1
        affected_households = -1   
        restored_households = -1

        # TODO: Validate all user input.
        while (not (outage_duration > MIN_OUTAGE_DURATION and outage_duration < MAX_OUTAGE_DURATION)):
            outage_duration = int(input('How long has the outage been going on for (hours)? '))
        
        while (not (affected_households > MIN_AFFECTED_HOUSEHOLDS)):
            affected_households = int(input('How many houses have been affected by the outage? '))

        while (not (restored_households > MIN_RESTORED_HOUSEHOLDS and restored_households <= affected_households)):
            restored_households = int(input('How many houses have been restored? '))

        # TODO: Calculate and display period-level and district-level results.
        percent_restored = restored_households / affected_households * 100
        total_outage_duration = total_outage_duration + outage_duration
        total_restored_households = total_restored_households + restored_households
        total_affected_households = total_affected_households + affected_households

    

        # TODO: Print a final completion message.
        print("Percentage restored:", percent_restored, "\n")

        if p == 1:
            print("-- Morning Period --")
        elif p == 2:
            print("-- Afternoon Period --")
        else:
            print("-- Night Period --")
        




    average_outage = total_outage_duration / 3
    overall_restoration = total_restored_households / total_affected_households * 100
    print("Average outage duration:", average_outage)
    print("Total houses affected:", total_affected_households)
    print("Total houses restored:", total_restored_households)
    print("Percentage restored overall:", overall_restoration, "\n")
    total_outage_duration = 0
    total_restored_households = 0
    total_affected_households = 0