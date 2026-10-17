import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.IOException;

public class BankAccount {
    int previoustransaction;
    int balance;
    String customerid;
    String customername;

    BankAccount(String cname, String cid) {
        customerid = cid;
        customername = cname;
    }

    void deposit(int amt) {
        if (amt != 0) {
            balance += amt;
            previoustransaction = amt;
            System.out.println("Rupees " + amt + " was deposited into your account.");
        }
    }

    void withdraw(int amt) {
        if (amt != 0) {
            balance -= amt;
            previoustransaction = -amt;
            System.out.println("Rupees " + amt + " was withdrawn from your account.");
        }
    }

    void viewprevtransaction() {
        if (previoustransaction > 0) {
            System.out.println("Rupees " + previoustransaction + " was deposited into your account.");
        } else if (previoustransaction < 0) {
            System.out.println("Rupees " + (-(previoustransaction)) + " was withdrawn from your account.");
        } else {
            System.out.println("No transactions yet.");
        }
    }

    void showmenu() {
        try (BufferedReader intinput = new BufferedReader(new InputStreamReader(System.in))) {
            do {
                System.out.println("")
            }
        }
    }
}
