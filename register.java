import java.util.Scanner;

public class Register {
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        System.out.print("Enter your name: ");
        String name = sc.nextLine();

        System.out.print("Create username: ");
        String username = sc.nextLine();

        System.out.print("Create password: ");
        String password = sc.nextLine();

        System.out.print("Enter your age: ");
        int age = sc.nextInt();

        System.out.println("\nRegistration Successful!");
        System.out.println("Name: " + name);
        System.out.println("Username: " + username);
        System.out.println("Age: " + age);

        sc.close();
    }
}