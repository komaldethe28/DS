import mpi.*;

public class ArraySumMPI {

    public static void main(String[] args)
    throws Exception {

        MPI.Init(args);

        int rank = MPI.COMM_WORLD.Rank();
        int size = MPI.COMM_WORLD.Size();

        int[] array =
        {1,2,3,4,5,6,7,8,9,10};

        int n = array.length;

        int localSum = 0;

        int startIndex =
        rank * (n / size);

        int endIndex =
        (rank == size - 1)
        ? (n - 1)
        : (startIndex + (n / size) - 1);

        for(int i = startIndex;
            i <= endIndex; i++) {

            localSum += array[i];
        }

        System.out.println(
        "Process " + rank +
        " Local Sum = " + localSum);

        int[] local =
        new int[]{localSum};

        int[] global =
        new int[1];

        MPI.COMM_WORLD.Reduce(
            local,0,
            global,0,
            1,
            MPI.INT,
            MPI.SUM,
            0
        );

        if(rank == 0) {

            System.out.println(
            "Global Sum = " +
            global[0]);
        }

        MPI.Finalize();
    }
}