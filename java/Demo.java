import java.time.Instant;
import java.util.*;
import java.util.concurrent.*;
import java.util.function.IntFunction;
import java.util.stream.IntStream;

public class Demo {
    record Run(List<String> trace, String state) {}

    static Run run(boolean alternate) throws Exception {
        var replicas=List.of(new Maintenance.Replica("a","east",true),
            new Maintenance.Replica("b","west",true),
            new Maintenance.Replica("c",alternate?"north":"west",true));
        var r=List.of(Maintenance.assess(replicas,"a"),Maintenance.assess(replicas,"b"));
        return new Run(r,"Host A · "+r.get(0));
    }

    static void equal(Object expected, Object actual) {
        if (!Objects.equals(expected,actual))
            throw new AssertionError("Expected "+expected+", got "+actual);
    }

    public static void main(String[] args) throws Exception {
        for (boolean alt : List.of(false,true)) {
            var run = run(alt);
            var trace = run.trace();
            equal(List.of(alt?"CAN_DRAIN":"DEFER","CAN_DRAIN"),trace);
            System.out.println((alt?"Alternate":"Baseline")+" → "+run);
        }
    }
}
