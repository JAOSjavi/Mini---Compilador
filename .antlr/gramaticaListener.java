// Generated from c:/Users/Javier/Desktop/Mini - Compilador/gramatica.g4 by ANTLR 4.13.1
import org.antlr.v4.runtime.tree.ParseTreeListener;

/**
 * This interface defines a complete listener for a parse tree produced by
 * {@link gramaticaParser}.
 */
public interface gramaticaListener extends ParseTreeListener {
	/**
	 * Enter a parse tree produced by {@link gramaticaParser#program}.
	 * @param ctx the parse tree
	 */
	void enterProgram(gramaticaParser.ProgramContext ctx);
	/**
	 * Exit a parse tree produced by {@link gramaticaParser#program}.
	 * @param ctx the parse tree
	 */
	void exitProgram(gramaticaParser.ProgramContext ctx);
	/**
	 * Enter a parse tree produced by {@link gramaticaParser#statement}.
	 * @param ctx the parse tree
	 */
	void enterStatement(gramaticaParser.StatementContext ctx);
	/**
	 * Exit a parse tree produced by {@link gramaticaParser#statement}.
	 * @param ctx the parse tree
	 */
	void exitStatement(gramaticaParser.StatementContext ctx);
	/**
	 * Enter a parse tree produced by {@link gramaticaParser#deviceDecl}.
	 * @param ctx the parse tree
	 */
	void enterDeviceDecl(gramaticaParser.DeviceDeclContext ctx);
	/**
	 * Exit a parse tree produced by {@link gramaticaParser#deviceDecl}.
	 * @param ctx the parse tree
	 */
	void exitDeviceDecl(gramaticaParser.DeviceDeclContext ctx);
	/**
	 * Enter a parse tree produced by {@link gramaticaParser#rule}.
	 * @param ctx the parse tree
	 */
	void enterRule(gramaticaParser.RuleContext ctx);
	/**
	 * Exit a parse tree produced by {@link gramaticaParser#rule}.
	 * @param ctx the parse tree
	 */
	void exitRule(gramaticaParser.RuleContext ctx);
	/**
	 * Enter a parse tree produced by {@link gramaticaParser#condition}.
	 * @param ctx the parse tree
	 */
	void enterCondition(gramaticaParser.ConditionContext ctx);
	/**
	 * Exit a parse tree produced by {@link gramaticaParser#condition}.
	 * @param ctx the parse tree
	 */
	void exitCondition(gramaticaParser.ConditionContext ctx);
	/**
	 * Enter a parse tree produced by {@link gramaticaParser#actionBlock}.
	 * @param ctx the parse tree
	 */
	void enterActionBlock(gramaticaParser.ActionBlockContext ctx);
	/**
	 * Exit a parse tree produced by {@link gramaticaParser#actionBlock}.
	 * @param ctx the parse tree
	 */
	void exitActionBlock(gramaticaParser.ActionBlockContext ctx);
	/**
	 * Enter a parse tree produced by {@link gramaticaParser#action}.
	 * @param ctx the parse tree
	 */
	void enterAction(gramaticaParser.ActionContext ctx);
	/**
	 * Exit a parse tree produced by {@link gramaticaParser#action}.
	 * @param ctx the parse tree
	 */
	void exitAction(gramaticaParser.ActionContext ctx);
	/**
	 * Enter a parse tree produced by {@link gramaticaParser#comparator}.
	 * @param ctx the parse tree
	 */
	void enterComparator(gramaticaParser.ComparatorContext ctx);
	/**
	 * Exit a parse tree produced by {@link gramaticaParser#comparator}.
	 * @param ctx the parse tree
	 */
	void exitComparator(gramaticaParser.ComparatorContext ctx);
}