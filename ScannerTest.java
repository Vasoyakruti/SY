import java.util.*;
class ScannerTest
{
	public static void main(String srgs[])
	{
		Scanner sc=new Scanner(System.in);
		System.out.println("Enter your rollno : ");
		int rn=sc.nextInt();
		System.out.println("Enter your name : ");
		String nm=sc.next();
		System.out.println("Enter your fees : ");
		double fee=sc.nextdouble();
		System.out.println("Enter your Stream : ");
		String Stream=sc.next();
		System.out.println("rollno:"+rn+ "\n name:" +nm+ "\n fees:" +fee+ "\n Stream:" +Stream);
	}
}