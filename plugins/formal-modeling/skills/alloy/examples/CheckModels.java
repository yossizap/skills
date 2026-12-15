import edu.mit.csail.sdg.alloy4.A4Reporter;
import edu.mit.csail.sdg.ast.Command;
import edu.mit.csail.sdg.parser.CompModule;
import edu.mit.csail.sdg.parser.CompUtil;
import edu.mit.csail.sdg.translator.*;
public class CheckModels {
  public static void main(String[] paths) throws Exception {
    if(paths.length != 2) throw new IllegalArgumentException("pass positive and negative model paths");
    for(int file=0;file<paths.length;file++){
      CompModule model=CompUtil.parseEverything_fromFile(A4Reporter.NOP,null,paths[file]);
      int runs=0,checks=0;
      for(Command c:model.getAllCommands()){
        A4Solution solution=TranslateAlloyToKodkod.execute_command(
          A4Reporter.NOP, model.getAllReachableSigs(), c, new A4Options());
        boolean expected=!c.check || file==1;
        if(solution.satisfiable()!=expected)
          throw new AssertionError(paths[file]+" "+c.label+" unexpected SAT="+solution.satisfiable());
        if(c.check)checks++;else runs++;
        System.out.println(paths[file]+" "+c.label+" SAT="+solution.satisfiable());
      }
      if(runs!=1 || checks!=1) throw new AssertionError("expected one witness and one assertion command");
    }
  }
}
