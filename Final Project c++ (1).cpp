#include <iostream>
#include <string>
#include <cstdlib>
#include <ctime>
#include <thread>
#include <chrono>

// Base class representing a player
class Player {
protected:
    std::string name;
    int score;

public:
    // Constructor
    Player(const std::string& playerName) : name(playerName), score(0) {}

    virtual ~Player() {}

    // Get the player's name
    std::string getName() const { return name; }

    // Get the player's score
    int getScore() const { return score; }

    // Increment the player's score
    void addScore() { ++score; }

    // Pure virtual function for player role
    virtual std::string getRole() const = 0;
};

// Derived class for the user as a shooter
class Shooter : public Player {
public:
    Shooter(const std::string& playerName) : Player(playerName) {}

    std::string getRole() const override {
        return "Shooter (User-controlled)";
    }
};

// Derived class for AI as a goalkeeper
class Goalkeeper : public Player {
public:
    Goalkeeper(const std::string& playerName) : Player(playerName) {}

    std::string getRole() const override {
        return "Goalkeeper (AI-controlled)";
    }

    // Simulate AI's ability to block the shot
    bool blockShot() {
        return rand() % 100 < 50; // 50% chance of blocking the shot
    }
};

// Game class to handle the game flow
class Game {
private:
    Shooter player;
    Goalkeeper ai;

public:
    Game(const std::string& playerName)
        : player(playerName), ai("AI Goalkeeper") {}

    void start() {
        std::cout << "\n--- Penalty Shootout Begins ---\n";
        std::this_thread::sleep_for(std::chrono::seconds(1));

        for (int round = 1; round <= 5; ++round) {
            std::cout << "\nRound " << round << ": ";
            if (takeShot()) {
                player.addScore();
                std::cout << player.getName() << " scored!\n";
            }
            else {
                std::cout << "The shot was blocked by " << ai.getName() << "!\n";
            }
            std::this_thread::sleep_for(std::chrono::seconds(1));
        }

        // Display final results
        displayResults();
    }

private:
    bool takeShot() {
        try {
            std::cout << "Choose your shot direction (1: Left, 2: Center, 3: Right): ";
            int direction;
            std::cin >> direction;

            if (direction < 1 || direction > 3) {
                throw std::invalid_argument("Invalid direction! Must be 1, 2, or 3.");
            }

            // AI guesses the direction
            int aiGuess = rand() % 3 + 1;

            // Check if AI guessed correctly
            return aiGuess != direction;
        }
        catch (const std::exception& e) {
            std::cout << "Error: " << e.what() << "\n";
            return false; // Treat invalid input as a missed shot
        }
    }

    void displayResults() {
        std::cout << "\n--- Final Score ---\n";
        std::cout << player.getName() << ": " << player.getScore() << "\n";
        std::cout << ai.getName() << ": 0 (Goalkeepers don't score!)\n";

        if (player.getScore() > 3) {
            std::cout << "Congratulations! You won the shootout!\n";
        }
        else {
            std::cout << "Better luck next time. The AI prevailed.\n";
        }
    }
};

// Function to display the main menu
void displayMenu() {
    std::cout << "\nFootball Penalty Shootout\n";
    std::cout << "1. Start Game\n";
    std::cout << "2. View Player Roles\n";
    std::cout << "3. Exit\n";
    std::cout << "Enter your choice: ";
}

int main() {
    srand(static_cast<unsigned>(time(0))); // Seed random number generator

    int choice;
    std::string playerName;

    std::cout << "Welcome to the Football Penalty Shootout Game!\n";
    std::cout << "Please enter your name: ";
    std::getline(std::cin, playerName);

    Game game(playerName);

    do {
        displayMenu();
        std::cin >> choice;

        switch (choice) {
        case 1:
            game.start();
            break;
        case 2:
            std::cout << "\nPlayer Roles:\n";
            std::cout << " - " << playerName << ": Shooter (Your role)\n";
            std::cout << " - AI Goalkeeper: Tries to block your shots\n";
            break;
        case 3:
            std::cout << "Exiting the game. Goodbye!\n";
            break;
        default:
            std::cout << "Invalid choice. Please try again.\n";
        }
    } while (choice != 3);

    return 0;
}
