class endsem
{
    public static void main(String[] args) 
    {
        int[] marks;
        marks = new int[10];
        for(int i = 0;i<marks.length;i++)
        {
            marks[i] = i*2;
            System.out.println(marks[i]);
        }

        int[] marks2 = { 1, 2, 3, 4, 5, 6 };
        for(int mark:marks2)
        {
            System.out.println(mark);
        }
        System.out.println(marks2.length);
    }
}
