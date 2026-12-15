class Solution:
    def minNumberOfHours(self, initialEnergy, initialExperience, energy, experience):
        hours = 0

        # Energy needed
        total_energy = sum(energy)
        if initialEnergy <= total_energy:
            hours += total_energy - initialEnergy + 1

        # Experience needed
        exp = initialExperience

        for e in experience:
            if exp <= e:
                hours += e - exp + 1
                exp = e + 1

            exp += e

        return hours